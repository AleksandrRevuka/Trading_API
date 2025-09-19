from pydantic import SecretStr
from pydantic_settings import BaseSettings

from src.config.base_config import BaseSet


class UvicornConfig(BaseSet, BaseSettings):
    HOST: str
    PORT: int
    LOG_LEVEL: str
    RELOAD: bool


class Settings(BaseSet, BaseSettings):
    secret_key: str = "secret key"
    algorithm: str = "HS256"

    mail_username: str = "example@meta.ua"
    mail_password: SecretStr = ""
    mail_from: str = "example@meta.ua"
    mail_port: int = 465
    mail_server: str = "smtp.meta.ua"

security_config = Settings()

uvicorn_config = UvicornConfig()

__all__ = ["uvicorn_config", "security_config"]