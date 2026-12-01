from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import Field

class Settings(BaseSettings):
    app_env: str = "development"
    cors_origins: str = "http://127.0.0.1:5500,http://localhost:5500"
    stockfish_path: str = ""
    target_elo: int = Field(default=2000, ge=800, le=3000)
    engine_time_limit: float = Field(default=0.8, gt=0.05, le=10)
    engine_depth: int = Field(default=14, ge=1, le=30)
    openai_compatible_base_url: str = ""
    openai_compatible_api_key: str = ""
    openai_compatible_model: str = ""

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

settings = Settings()
