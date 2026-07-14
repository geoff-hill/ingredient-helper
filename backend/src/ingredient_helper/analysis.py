from dataclasses import dataclass

from ingredient_helper.model_profiles import get_default_model_profile
from ingredient_helper.providers.openrouter import OpenRouterClient, OpenRouterError
from ingredient_helper.schemas import AnalysisResult


class AnalysisServiceError(Exception):
    pass


class ModelConfigurationError(AnalysisServiceError):
    pass


class ModelProviderError(AnalysisServiceError):
    pass


@dataclass(frozen=True)
class ModelAnalysis:
    result: AnalysisResult
    model_profile: str
    provider_model: str
    provider_response_id: str | None
    prompt_tokens: int | None
    completion_tokens: int | None
    total_tokens: int | None
    estimated_cost_usd: float
    retry_count: int = 0


async def analyze_ingredient_image(image_bytes: bytes, content_type: str) -> ModelAnalysis:
    profile = get_default_model_profile()

    try:
        provider_result = await OpenRouterClient(profile).analyze_image(
            image_bytes=image_bytes,
            content_type=content_type,
        )
    except OpenRouterError as error:
        if error.is_configuration_error:
            raise ModelConfigurationError(str(error)) from error
        raise ModelProviderError(str(error)) from error

    return ModelAnalysis(
        result=provider_result.result,
        model_profile=profile.name,
        provider_model=profile.provider_model,
        provider_response_id=provider_result.provider_response_id,
        prompt_tokens=provider_result.prompt_tokens,
        completion_tokens=provider_result.completion_tokens,
        total_tokens=provider_result.total_tokens,
        estimated_cost_usd=provider_result.estimated_cost_usd,
        retry_count=0,
    )
