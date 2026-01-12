from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict()

    CORS_ORIGINS: list[str] = ["http://localhost:5173"]
    HOST: str = "0.0.0.0"
    PORT: int = 8000

    DATABASE_URL: str = "sqlite+aiosqlite:///database.db"
    DATABASE_DEBUG: bool = False

    title: str = "Resonate API"
    version: str = "0.1.0"
    description: str = "Worship Setlist Management System"


settings = Settings()
