class Settings:
    CORS_ORIGINS: list[str] = ["http://localhost:5173"]
    HOST: str = "0.0.0.0"
    PORT: int = 8000

    title: str = "Resonate API"
    version: str = "0.1.0"
    description: str = "Worship Setlist Management System"


settings = Settings()
