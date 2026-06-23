from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    database_url: str = "postgresql+asyncpg://inova:inova@postgres:5432/inova"
    redis_url: str = "redis://redis:6379/0"
    rabbitmq_url: str = "amqp://inova:inova@rabbitmq:5672/"
    jwt_secret: str = "change-me-in-production"
    cors_origins: list[str] = ["http://localhost:3000"]

    model_config = SettingsConfigDict(env_file=".env")


settings = Settings()
