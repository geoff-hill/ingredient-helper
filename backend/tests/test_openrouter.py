import json
import logging
from typing import Any

import httpx
import pytest
from pydantic import SecretStr

from ingredient_helper.model_profiles import ModelProfile
from ingredient_helper.providers.openrouter import OpenRouterClient, OpenRouterError
from ingredient_helper.settings import settings


@pytest.fixture
def anyio_backend() -> str:
    return "asyncio"


def _profile() -> ModelProfile:
    return ModelProfile(
        name="test-profile",
        provider="openrouter",
        provider_model="openai/gpt-4o-mini",
        input_cost_per_million_tokens_usd=0.15,
        output_cost_per_million_tokens_usd=0.60,
        timeout_seconds=5.0,
        structured_output=True,
        hosted=True,
    )


def _valid_result() -> dict[str, Any]:
    return {
        "ingredient": {
            "english_name": "Lotus root",
            "native_name": "",
            "pinyin": "",
            "category": "vegetable",
            "region_or_cuisine": "East Asian",
        },
        "explanation": "A crisp root vegetable with a mild, slightly sweet taste.",
        "common_uses": ["Stir-fries", "Soups"],
        "recipe_ideas": ["Stir-fry", "Soup", "Chips"],
        "beginner_recommendation": "Slice thinly and stir-fry.",
        "warnings_or_uncertainties": ["Confirm with a clearer image if unsure."],
    }


@pytest.mark.anyio
async def test_openrouter_client_sends_image_and_parses_structured_output(
    monkeypatch,
    caplog,
) -> None:
    captured_request: dict[str, Any] = {}

    class FakeResponse:
        status_code = 200
        headers = {"x-request-id": "req-success"}

        def raise_for_status(self) -> None:
            return None

        def json(self) -> dict[str, Any]:
            return {
                "id": "openrouter-response-123",
                "choices": [
                    {"message": {"content": json.dumps(_valid_result())}},
                ],
                "usage": {
                    "prompt_tokens": 1000,
                    "completion_tokens": 500,
                    "total_tokens": 1500,
                },
            }

    class FakeAsyncClient:
        def __init__(self, *, timeout: float) -> None:
            captured_request["timeout"] = timeout

        async def __aenter__(self) -> "FakeAsyncClient":
            return self

        async def __aexit__(self, *args: object) -> None:
            return None

        async def post(
            self,
            url: str,
            *,
            headers: dict[str, str],
            json: dict[str, Any],
        ) -> FakeResponse:
            captured_request["url"] = url
            captured_request["headers"] = headers
            captured_request["json"] = json
            return FakeResponse()

    monkeypatch.setattr(settings, "openrouter_api_key", SecretStr("test-key"))
    monkeypatch.setattr(settings, "openrouter_base_url", "https://openrouter.example/api/v1")
    monkeypatch.setattr(httpx, "AsyncClient", FakeAsyncClient)

    caplog.set_level(logging.INFO, logger="uvicorn.error")

    result = await OpenRouterClient(_profile()).analyze_image(
        image_bytes=b"image-bytes",
        content_type="image/png",
    )

    assert result.result.ingredient.english_name == "Lotus root"
    assert result.provider_response_id == "openrouter-response-123"
    assert result.prompt_tokens == 1000
    assert result.completion_tokens == 500
    assert result.total_tokens == 1500
    assert result.estimated_cost_usd == 0.00045
    assert captured_request["timeout"] == 5.0
    assert captured_request["url"] == "https://openrouter.example/api/v1/chat/completions"
    assert captured_request["headers"]["Authorization"] == "Bearer test-key"
    payload = captured_request["json"]
    assert payload["model"] == "openai/gpt-4o-mini"
    assert payload["response_format"]["type"] == "json_schema"
    assert payload["response_format"]["json_schema"]["strict"] is True
    assert payload["provider"] == {"require_parameters": True}
    assert payload["max_tokens"] == 1200
    assert "max_completion_tokens" not in payload
    user_content = payload["messages"][1]["content"]
    assert user_content[0]["type"] == "text"
    assert user_content[1]["image_url"]["url"].startswith("data:image/png;base64,")
    log_output = caplog.text
    assert "OpenRouter request: url=https://openrouter.example/api/v1/chat/completions" in log_output
    assert "timeout_seconds=5.0" in log_output
    assert "headers={'Authorization': 'Bearer <redacted sha256:" in log_output
    assert "'Content-Type': 'application/json'" in log_output
    assert "'X-Title': 'Ingredient Helper'" in log_output
    assert "'provider': {'require_parameters': True}" in log_output
    assert "'response_format': {'type': 'json_schema'" in log_output
    assert "'image_url': {'kind': 'data-url', 'media_type': 'image/png'" in log_output
    assert "OpenRouter response: url=https://openrouter.example/api/v1/chat/completions status_code=200 headers={'x-request-id': 'req-success'}" in log_output
    assert "test-key" not in log_output
    assert "image-bytes" not in log_output


@pytest.mark.anyio
async def test_openrouter_client_logs_error_body(monkeypatch, caplog) -> None:
    class FakeResponse:
        status_code = 404
        headers = {"content-type": "application/json", "x-request-id": "req-404"}
        text = '{"error":{"message":"No endpoints found matching required parameters"}}'

        def raise_for_status(self) -> None:
            request = httpx.Request("POST", "https://openrouter.example/api/v1/chat/completions")
            response = httpx.Response(
                self.status_code,
                headers=self.headers,
                text=self.text,
                request=request,
            )
            raise httpx.HTTPStatusError("not found", request=request, response=response)

    class FakeAsyncClient:
        def __init__(self, *, timeout: float) -> None:
            return None

        async def __aenter__(self) -> "FakeAsyncClient":
            return self

        async def __aexit__(self, *args: object) -> None:
            return None

        async def post(
            self,
            url: str,
            *,
            headers: dict[str, str],
            json: dict[str, Any],
        ) -> FakeResponse:
            return FakeResponse()

    monkeypatch.setattr(settings, "openrouter_api_key", SecretStr("test-key"))
    monkeypatch.setattr(settings, "openrouter_base_url", "https://openrouter.example/api/v1")
    monkeypatch.setattr(httpx, "AsyncClient", FakeAsyncClient)
    caplog.set_level(logging.INFO, logger="uvicorn.error")

    with pytest.raises(OpenRouterError, match="OpenRouter returned status 404"):
        await OpenRouterClient(_profile()).analyze_image(
            image_bytes=b"image-bytes",
            content_type="image/png",
        )

    log_output = caplog.text
    assert "OpenRouter response: url=https://openrouter.example/api/v1/chat/completions status_code=404" in log_output
    assert "OpenRouter error response: url=https://openrouter.example/api/v1/chat/completions status_code=404" in log_output
    assert "No endpoints found matching required parameters" in log_output
    assert "test-key" not in log_output
    assert "image-bytes" not in log_output


@pytest.mark.anyio
async def test_openrouter_client_requires_api_key(monkeypatch) -> None:
    monkeypatch.setattr(settings, "openrouter_api_key", None)

    try:
        await OpenRouterClient(_profile()).analyze_image(
            image_bytes=b"image-bytes",
            content_type="image/png",
        )
    except OpenRouterError as error:
        assert error.is_configuration_error is True
        assert str(error) == "OpenRouter API key is not configured."
    else:
        raise AssertionError("Expected OpenRouterError")
