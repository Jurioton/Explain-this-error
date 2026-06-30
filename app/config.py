from pydantic_settings import BaseSettings
import os
class Settings(BaseSettings):
    database_url: str
    ollama_host: str = "http://localhost:11434"
    ollama_model: str = "qwen2.5-coder:7b"
    gemini_api_key: str = os.getenv("GEMINI_API_KEY")
    gemini_model: str = "gemini-2.5-flash"
    confidence_threshold: float = 0.6
    similarity_threshold: float = 0.85

    class Config:
        env_file = ".env"

settings = Settings()