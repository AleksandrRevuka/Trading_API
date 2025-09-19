from pydantic_settings import BaseSettings, SettingsConfigDict


class BaseSet(BaseSettings):
    model_config = SettingsConfigDict(
        frozen=True, extra="ignore", env_file=".env", env_file_encoding="utf-8"
    )
