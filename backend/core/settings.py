"""
Application settings loaded from environment variables.
"""
from functools import lru_cache
from typing import Optional
from pydantic import Field
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """
    Application settings with environment variable support.
    """
    # Application
    APP_NAME: str = "Backend API"
    APP_VERSION: str = "1.0.0"
    DEBUG: bool = Field(False, env="DEBUG")
    
    # Server
    HOST: str = Field("0.0.0.0", env="HOST")
    PORT: int = Field(8000, env="PORT")
    
    # Database
    DATABASE_URL: str = Field(
        "sqlite:///./app.db",
        env="DATABASE_URL"
    )
    DATABASE_ECHO: bool = Field(False, env="DATABASE_ECHO")
    
    # Redis (placeholder)
    REDIS_URL: str = Field("redis://localhost:6379", env="REDIS_URL")
    REDIS_ENABLED: bool = Field(False, env="REDIS_ENABLED")
    
    # Security
    SECRET_KEY: str = Field("your-secret-key", env="SECRET_KEY")
    ALGORITHM: str = Field("HS256", env="ALGORITHM")
    ACCESS_TOKEN_EXPIRE_MINUTES: int = Field(30, env="ACCESS_TOKEN_EXPIRE_MINUTES")
    
    # CORS
    CORS_ORIGINS: list[str] = Field(["*"], env="CORS_ORIGINS")
    
    # Logging
    LOG_LEVEL: str = Field("INFO", env="LOG_LEVEL")
    LOG_FORMAT: str = Field(
        "%(asctime)s - %(name)s - %(levelname)s - %(message)s",
        env="LOG_FORMAT"
    )
    
    class Config:
        env_file = ".env"
        case_sensitive = True


@lru_cache()
def get_settings() -> Settings:
    """
    Get cached settings instance.
    """
    return Settings()