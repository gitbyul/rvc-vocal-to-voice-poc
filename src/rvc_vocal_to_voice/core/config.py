from functools import lru_cache
from typing import Literal

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        env_prefix="RVC_VTV_",
        extra="ignore",
    )

    app_name: str = "RVC Vocal To Voice POC"
    environment: str = "local"
    api_prefix: str = "/api"
    database_url: str = "sqlite:///./var/app.db"
    storage_root: str = "./var/storage"
    model_runtime_mode: Literal["fake", "local"] = "fake"
    allow_downloads: bool = False
    cors_origins: list[str] = Field(default_factory=list)
    audit_retention_days: int = 365


@lru_cache
def get_settings() -> Settings:
    return Settings()
