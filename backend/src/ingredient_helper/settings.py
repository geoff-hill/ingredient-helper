from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "Ingredient Helper API"
    environment: str = "local"
    cors_origins: list[str] = ["http://localhost:5173", "http://127.0.0.1:5173"]

    model_config = SettingsConfigDict(
        env_prefix="INGREDIENT_HELPER_",
        env_file=".env",
        env_file_encoding="utf-8",
    )


settings = Settings()
