from dotenv import load_dotenv
from pydantic_settings import BaseSettings
from functools import lru_cache

# Load .env into os.environ so LangChain/LangSmith SDK can read tracing config
load_dotenv()

class Settings(BaseSettings):
    primary_model: str = "gemma4:e2b"
    fallback_model: str = "gemma4:e2b"

    langchain_tracing_v2: bool = True
    langchain_api_key: str = "langchain_default_api_key"
    langchain_project: str = "rag-production"
    ollama_base_url: str = "http://ollama:11434"

    app_env: str = "development"
    log_level: str = "INFO"
    rate_limit_per_minute: int = 20
    cache_ttl_seconds: int = 300
    max_retries: int = 3

    model_config = {"env_file": ".env", "extra": "ignore"}

    @property
    def is_production(self) -> bool:
        return self.app_env == "production"

@lru_cache
def get_settings() -> Settings:
    """Cached settings instance - loaded once, reused everywhere."""
    return Settings()