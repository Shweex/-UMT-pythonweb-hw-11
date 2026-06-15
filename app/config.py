from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    web_port: int = 8000

    db_host: str = "db"
    db_port: int = 5432
    db_name: str = "contacts_db"
    db_user: str = "postgres"
    db_password: str = "postgres"

    auth_jwt_secret: str
    auth_jwt_algorithm: str = "HS256"
    auth_jwt_access_expiration_seconds: int = 3600

    mail_jwt_secret: str
    mail_jwt_expiration_seconds: int = 172800
    mail_server: str
    mail_port: int = 465
    mail_username: str
    mail_password: str
    mail_from: str
    mail_from_name: str = "Contacts API"
    mail_starttls: bool = False
    mail_ssl_tls: bool = True

    cors_origins: str = "http://localhost:3000,http://127.0.0.1:3000"

    cloudinary_name: str
    cloudinary_api_key: str
    cloudinary_api_secret: str

    @property
    def database_url(self) -> str:
        return (
            f"postgresql+psycopg2://{self.db_user}:{self.db_password}"
            f"@{self.db_host}:{self.db_port}/{self.db_name}"
        )

    @property
    def cors_origins_list(self) -> list[str]:
        return [origin.strip() for origin in self.cors_origins.split(",") if origin.strip()]


@lru_cache
def get_settings() -> Settings:
    return Settings()
