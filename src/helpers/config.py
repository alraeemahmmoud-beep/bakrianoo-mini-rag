from pydantic_settings import BaseSettings
from pydantic import ConfigDict

class Settings(BaseSettings):
    model_config = ConfigDict(extra='ignore', env_file='.env')

    # Database settings
    POSTGRES_USERNAME: str = "user"
    POSTGRES_PASSWORD: str = "password"
    POSTGRES_HOST: str = "localhost"
    POSTGRES_PORT: int = 5432
    POSTGRES_MAIN_DATABASE: str = "rag_db"

    # LLM settings
    GENERATION_BACKEND: str = "openai"
    GENERATION_MODEL_ID: str = "gpt-3.5-turbo"
    EMBEDDING_BACKEND: str = "openai"
    EMBEDDING_MODEL_ID: str = "text-embedding-ada-002"
    EMBEDDING_MODEL_SIZE: int = 1536

    # Vector DB settings
    VECTOR_DB_BACKEND: str = "qdrant"

    # Language settings
    PRIMARY_LANG: str = "en"
    DEFAULT_LANG: str = "en"

def get_settings() -> Settings:
    return Settings()