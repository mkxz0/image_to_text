from functools import lru_cache
from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_prefix="DIOS_", env_file=".env", extra="ignore")
    app_name: str = "DIOS Core API"
    environment: str = "development"
    api_v1_prefix: str = "/api/v1"
    log_level: str = "INFO"

@lru_cache
def get_settings() -> Settings:
    return Settings()
