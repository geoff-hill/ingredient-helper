from dataclasses import dataclass

from ingredient_helper.settings import settings


@dataclass(frozen=True)
class ModelProfile:
    name: str
    provider: str
    provider_model: str
    input_cost_per_million_tokens_usd: float
    output_cost_per_million_tokens_usd: float
    timeout_seconds: float
    structured_output: bool
    hosted: bool


def get_default_model_profile() -> ModelProfile:
    return ModelProfile(
        name="openrouter-primary",
        provider="openrouter",
        provider_model=settings.openrouter_model,
        input_cost_per_million_tokens_usd=0.15,
        output_cost_per_million_tokens_usd=0.60,
        timeout_seconds=settings.openrouter_timeout_seconds,
        structured_output=True,
        hosted=True,
    )
