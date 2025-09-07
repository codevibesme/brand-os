import os
from dotenv import load_dotenv
from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict

# Detect environment
APP_ENV = os.getenv("APP_ENV", "development")

# 1. Load base .env first
load_dotenv(".env")

# 2. Then load environment-specific (overrides)
env_file = f".env.{APP_ENV}"
if os.path.exists(env_file):
    load_dotenv(env_file, override=True)

class Settings(BaseSettings):
    APP_ENV: str = Field(default="development", description="Application environment")

    OPENAI_API_KEY: str = Field(default="", description="OpenAI API key")
    GOOGLE_API_KEY: str = Field(default="", description="Google API key")

    MONGODB_URI: str = Field(default="", description="MongoDB URI")

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore"
    )
    
    @property
    def is_development(self) -> bool:
        return self.APP_ENV == "development"
    
    @property
    def is_production(self) -> bool:
        return self.APP_ENV == "production"

# Create settings instance
settings = Settings()