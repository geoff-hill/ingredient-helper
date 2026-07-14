from pydantic import BaseModel, ConfigDict, Field


class HealthResponse(BaseModel):
    status: str
    service: str
    environment: str


class Ingredient(BaseModel):
    model_config = ConfigDict(extra="forbid")

    english_name: str
    native_name: str
    pinyin: str
    category: str
    region_or_cuisine: str


class AnalysisResult(BaseModel):
    model_config = ConfigDict(extra="forbid")

    ingredient: Ingredient
    explanation: str
    common_uses: list[str] = Field(min_length=1)
    recipe_ideas: list[str] = Field(min_length=1)
    beginner_recommendation: str
    warnings_or_uncertainties: list[str]


class AnalysisResponse(BaseModel):
    analysis_id: str
    model_profile: str
    provider_model: str
    provider_response_id: str | None = None
    latency_ms: int = Field(ge=0)
    estimated_cost_usd: float = Field(ge=0)
    prompt_tokens: int | None = Field(default=None, ge=0)
    completion_tokens: int | None = Field(default=None, ge=0)
    total_tokens: int | None = Field(default=None, ge=0)
    retry_count: int = Field(default=0, ge=0)
    schema_valid: bool
    cache: str
    result: AnalysisResult


class ErrorResponse(BaseModel):
    detail: str
