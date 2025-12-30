from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    DATABASE_URL: str
    PROJECT_NAME: str = "FastAPI CRUD"

    model_config = SettingsConfigDict(
        env_file=".env",
        env_ignore_empty=True,
    )

settings = Settings()
