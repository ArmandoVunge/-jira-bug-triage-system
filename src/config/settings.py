"""
Application settings and configuration.

Loads configuration from environment variables and YAML files.
"""

from typing import Optional
from pydantic_settings import BaseSettings
from functools import lru_cache
import os


class JiraSettings(BaseSettings):
    """JIRA configuration."""
    url: str = os.getenv("JIRA_URL", "https://your-domain.atlassian.net")
    username: str = os.getenv("JIRA_USERNAME", "")
    api_token: str = os.getenv("JIRA_API_TOKEN", "")
    project_key: str = os.getenv("JIRA_PROJECT_KEY", "BT")
    timeout: int = 30
    max_retries: int = 3
    polling_interval: int = 300


class DatabaseSettings(BaseSettings):
    """Database configuration."""
    url: str = os.getenv("DATABASE_URL", "postgresql://user:password@localhost:5432/jira_triage")
    pool_size: int = 20
    max_overflow: int = 10
    pool_recycle: int = 3600
    echo: bool = False


class RedisSettings(BaseSettings):
    """Redis configuration."""
    host: str = os.getenv("REDIS_HOST", "localhost")
    port: int = int(os.getenv("REDIS_PORT", 6379))
    db: int = 0
    password: Optional[str] = os.getenv("REDIS_PASSWORD", None)
    ssl: bool = False


class CelerySettings(BaseSettings):
    """Celery configuration."""
    broker: str = os.getenv("CELERY_BROKER", "redis://localhost:6379/0")
    backend: str = os.getenv("CELERY_BACKEND", "redis://localhost:6379/0")
    task_serializer: str = "json"
    accept_content: list = ["json"]
    result_serializer: str = "json"
    timezone: str = "UTC"
    enable_utc: bool = True


class Settings(BaseSettings):
    """Main application settings."""
    
    # General
    environment: str = os.getenv("ENVIRONMENT", "development")
    debug: bool = os.getenv("DEBUG", "False").lower() == "true"
    api_host: str = os.getenv("API_HOST", "0.0.0.0")
    api_port: int = int(os.getenv("API_PORT", 8000))
    
    # Components
    jira: JiraSettings = JiraSettings()
    database: DatabaseSettings = DatabaseSettings()
    redis: RedisSettings = RedisSettings()
    celery: CelerySettings = CelerySettings()
    
    # Logging
    log_level: str = os.getenv("LOG_LEVEL", "INFO")
    log_format: str = os.getenv("LOG_FORMAT", "json")
    
    # Security
    webhook_secret: str = os.getenv("WEBHOOK_SECRET", "")
    
    class Config:
        """Pydantic config."""
        env_file = ".env"
        env_file_encoding = "utf-8"


@lru_cache()
def get_settings() -> Settings:
    """Get application settings (cached)."""
    return Settings()
