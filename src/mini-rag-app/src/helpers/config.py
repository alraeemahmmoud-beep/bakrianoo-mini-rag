from pydantic import BaseSettings

class Settings(BaseSettings):
    APP_NAME: str = "Mini RAG App"
    APP_VERSION: str = "1.0.0"

    class Config:
        env_file = ".env"

def get_settings() -> Settings:
    return Settings()