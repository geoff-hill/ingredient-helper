from pydantic import SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "Ingredient Helper API"
    environment: str = "local"
    log_level: str = "INFO"
    cors_origins: list[str] = ["http://localhost:5173", "http://127.0.0.1:5173"]
    max_upload_bytes: int = 5 * 1024 * 1024
    allowed_image_types: list[str] = ["image/jpeg", "image/png", "image/webp"]
    evaluation_log_enabled: bool = True
    evaluation_log_path: str = ".run/evaluations.jsonl"
    openrouter_api_key: SecretStr | None = None
    openrouter_base_url: str = "https://openrouter.ai/api/v1"
    openrouter_model: str = "openai/gpt-4o-mini"
    openrouter_timeout_seconds: float = 45.0

    model_config = SettingsConfigDict(
        env_prefix="INGREDIENT_HELPER_",
        env_file=".env",
        env_file_encoding="utf-8",
    )


settings = Settings()
