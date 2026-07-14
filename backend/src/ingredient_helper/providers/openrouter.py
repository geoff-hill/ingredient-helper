import base64
import hashlib
import json
import logging
from dataclasses import dataclass
from typing import Any

import httpx
from pydantic import ValidationError

from ingredient_helper.model_profiles import ModelProfile
from ingredient_helper.schemas import AnalysisResult
from ingredient_helper.settings import settings


logger = logging.getLogger("uvicorn.error")


class OpenRouterError(Exception):
    def __init__(self, message: str, *, is_configuration_error: bool = False) -> None:
        super().__init__(message)
        self.is_configuration_error = is_configuration_error


@dataclass(frozen=True)
class OpenRouterAnalysis:
    result: AnalysisResult
    provider_response_id: str | None
    prompt_tokens: int | None
    completion_tokens: int | None
    total_tokens: int | None
    estimated_cost_usd: float


class OpenRouterClient:
    def __init__(self, profile: ModelProfile) -> None:
        self._profile = profile

    async def analyze_image(self, *, image_bytes: bytes, content_type: str) -> OpenRouterAnalysis:
        api_key = settings.openrouter_api_key
        if api_key is None:
            raise OpenRouterError(
                "OpenRouter API key is not configured.",
                is_configuration_error=True,
            )

        payload = self._build_payload(image_bytes=image_bytes, content_type=content_type)
        headers = {
            "Authorization": f"Bearer {api_key.get_secret_value()}",
            "Content-Type": "application/json",
            "X-Title": "Ingredient Helper",
        }
        url = f"{settings.openrouter_base_url}/chat/completions"

        logger.info(
            "OpenRouter request: url=%s model=%s profile=%s timeout_seconds=%s headers=%s payload_summary=%s",
            url,
            self._profile.provider_model,
            self._profile.name,
            self._profile.timeout_seconds,
            _redact_headers(headers),
            _summarize_payload(payload),
        )

        try:
            async with httpx.AsyncClient(timeout=self._profile.timeout_seconds) as client:
                response = await client.post(
                    url,
                    headers=headers,
                    json=payload,
                )
                logger.info(
                    "OpenRouter response: url=%s status_code=%s headers=%s",
                    url,
                    response.status_code,
                    _redact_headers(dict(response.headers)),
                )
                response.raise_for_status()
        except httpx.HTTPStatusError as error:
            logger.warning(
                "OpenRouter error response: url=%s status_code=%s headers=%s body=%s",
                url,
                error.response.status_code,
                _redact_headers(dict(error.response.headers)),
                _truncate(error.response.text),
            )
            raise OpenRouterError(
                f"OpenRouter returned status {error.response.status_code}."
            ) from error
        except httpx.TimeoutException as error:
            raise OpenRouterError("OpenRouter request timed out.") from error
        except httpx.HTTPError as error:
            raise OpenRouterError("OpenRouter request failed.") from error

        try:
            body = response.json()
            content = _extract_message_content(body)
            raw_result = json.loads(content)
            result = AnalysisResult.model_validate(raw_result)
        except (KeyError, IndexError, TypeError, json.JSONDecodeError, ValidationError) as error:
            logger.warning(
                "OpenRouter invalid structured output: response_body=%s error=%s",
                _safe_json_for_log(response),
                repr(error),
            )
            raise OpenRouterError("OpenRouter returned invalid structured output.") from error

        usage = _parse_usage(body.get("usage", {}))
        return OpenRouterAnalysis(
            result=result,
            provider_response_id=_optional_string(body.get("id")),
            prompt_tokens=usage.prompt_tokens,
            completion_tokens=usage.completion_tokens,
            total_tokens=usage.total_tokens,
            estimated_cost_usd=self._estimate_cost(usage),
        )

    def _build_payload(self, *, image_bytes: bytes, content_type: str) -> dict[str, Any]:
        image_base64 = base64.b64encode(image_bytes).decode("ascii")
        image_url = f"data:{content_type};base64,{image_base64}"

        return {
            "model": self._profile.provider_model,
            "messages": [
                {
                    "role": "system",
                    "content": (
                        "You identify unfamiliar supermarket or pantry ingredients for home cooks. "
                        "Return only schema-valid JSON. Surface uncertainty instead of guessing."
                    ),
                },
                {
                    "role": "user",
                    "content": [
                        {
                            "type": "text",
                            "text": (
                                "Identify the ingredient in this image. Include practical common uses, "
                                "three recipe ideas, one beginner-friendly recommendation, and warnings "
                                "or uncertainties."
                            ),
                        },
                        {
                            "type": "image_url",
                            "image_url": {"url": image_url},
                        },
                    ],
                },
            ],
            "response_format": {
                "type": "json_schema",
                "json_schema": {
                    "name": "ingredient_analysis",
                    "strict": True,
                    "schema": AnalysisResult.model_json_schema(),
                },
            },
            "provider": {
                "require_parameters": True,
            },
            "temperature": 0.2,
            "max_tokens": 1200,
        }

    def _estimate_cost(self, usage: "TokenUsage") -> float:
        prompt_tokens = usage.prompt_tokens or 0
        completion_tokens = usage.completion_tokens or 0
        input_cost = prompt_tokens * self._profile.input_cost_per_million_tokens_usd / 1_000_000
        output_cost = completion_tokens * self._profile.output_cost_per_million_tokens_usd / 1_000_000
        return round(input_cost + output_cost, 8)


def _extract_message_content(body: dict[str, Any]) -> str:
    content = body["choices"][0]["message"]["content"]
    if isinstance(content, str):
        return content

    if isinstance(content, list):
        text_parts = [
            item["text"]
            for item in content
            if isinstance(item, dict) and item.get("type") == "text" and isinstance(item.get("text"), str)
        ]
        return "".join(text_parts)

    raise TypeError("Unsupported OpenRouter message content.")


@dataclass(frozen=True)
class TokenUsage:
    prompt_tokens: int | None
    completion_tokens: int | None
    total_tokens: int | None


def _parse_usage(usage: dict[str, Any]) -> TokenUsage:
    prompt_tokens = _number_from_usage(usage, "prompt_tokens")
    completion_tokens = _number_from_usage(usage, "completion_tokens")
    total_tokens = _number_from_usage(usage, "total_tokens")
    if total_tokens is None and prompt_tokens is not None and completion_tokens is not None:
        total_tokens = prompt_tokens + completion_tokens
    return TokenUsage(
        prompt_tokens=prompt_tokens,
        completion_tokens=completion_tokens,
        total_tokens=total_tokens,
    )


def _number_from_usage(usage: dict[str, Any], key: str) -> int | None:
    value = usage.get(key)
    if isinstance(value, int):
        return value
    if isinstance(value, float):
        return round(value)
    return None


def _optional_string(value: Any) -> str | None:
    if isinstance(value, str) and value:
        return value
    return None


def _redact_headers(headers: dict[str, str]) -> dict[str, str]:
    return {name: _redact_header_value(name, value) for name, value in headers.items()}


def _redact_header_value(name: str, value: str) -> str:
    if name.lower() not in {
        "authorization",
        "proxy-authorization",
        "set-cookie",
        "x-api-key",
    }:
        return value

    digest = hashlib.sha256(value.encode("utf-8")).hexdigest()[:12]
    parts = value.split(maxsplit=1)
    if parts:
        return f"{parts[0]} <redacted sha256:{digest}>"
    return f"<redacted sha256:{digest}>"


def _summarize_payload(payload: dict[str, Any]) -> dict[str, Any]:
    return {
        "model": payload.get("model"),
        "message_count": len(payload.get("messages", [])),
        "messages": [_summarize_message(message) for message in payload.get("messages", [])],
        "response_format": _summarize_response_format(payload.get("response_format", {})),
        "provider": payload.get("provider"),
        "temperature": payload.get("temperature"),
        "max_tokens": payload.get("max_tokens"),
    }


def _summarize_message(message: dict[str, Any]) -> dict[str, Any]:
    content = message.get("content")
    if isinstance(content, str):
        return {
            "role": message.get("role"),
            "content_type": "text",
            "text_length": len(content),
            "text_preview": _truncate(content, limit=160),
        }

    if isinstance(content, list):
        return {
            "role": message.get("role"),
            "content_type": "parts",
            "parts": [_summarize_content_part(part) for part in content],
        }

    return {
        "role": message.get("role"),
        "content_type": type(content).__name__,
    }


def _summarize_content_part(part: dict[str, Any]) -> dict[str, Any]:
    part_type = part.get("type")
    if part_type == "text":
        text = part.get("text", "")
        return {
            "type": "text",
            "text_length": len(text),
            "text_preview": _truncate(text, limit=160),
        }

    if part_type == "image_url":
        image_url = part.get("image_url", {}).get("url", "")
        return {
            "type": "image_url",
            "image_url": _summarize_data_url(image_url),
        }

    return {"type": part_type}


def _summarize_data_url(value: str) -> dict[str, Any]:
    if not value.startswith("data:") or ";base64," not in value:
        return {
            "kind": "non-data-url",
            "length": len(value),
        }

    metadata, encoded = value.split(";base64,", 1)
    return {
        "kind": "data-url",
        "media_type": metadata.removeprefix("data:"),
        "base64_length": len(encoded),
        "estimated_bytes": len(encoded) * 3 // 4,
    }


def _summarize_response_format(response_format: dict[str, Any]) -> dict[str, Any]:
    json_schema = response_format.get("json_schema", {})
    schema = json_schema.get("schema", {})
    return {
        "type": response_format.get("type"),
        "json_schema_name": json_schema.get("name"),
        "strict": json_schema.get("strict"),
        "schema_type": schema.get("type"),
        "schema_required": schema.get("required"),
        "schema_property_names": sorted(schema.get("properties", {}).keys()),
    }


def _safe_json_for_log(response: httpx.Response) -> str:
    try:
        return _truncate(json.dumps(response.json(), sort_keys=True))
    except json.JSONDecodeError:
        return _truncate(response.text)


def _truncate(value: str, *, limit: int = 2000) -> str:
    if len(value) <= limit:
        return value
    return f"{value[:limit]}...<truncated {len(value) - limit} chars>"
