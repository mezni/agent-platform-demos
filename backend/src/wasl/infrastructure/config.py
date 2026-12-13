from __future__ import annotations

from functools import lru_cache

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_prefix="WASL_",
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    app_name: str = "Wasl Studio API"
    environment: str = "development"
    api_prefix: str = "/api/v1"
    database_url: str = "sqlite+aiosqlite:///./wasl_studio.db"
    secret_key: str = "dev-secret-change-me-in-production"
    access_token_ttl_minutes: int = 720
    cors_origins: list[str] = Field(
        default_factory=lambda: ["http://localhost:5173", "http://127.0.0.1:5173"]
    )
    auto_create_tables: bool = True
    seed_demo: bool = True
    require_auth: bool = False


@lru_cache
def get_settings() -> Settings:
    return Settings()
