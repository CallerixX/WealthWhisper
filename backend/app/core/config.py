from pydantic_settings import BaseSettings
from typing import List, Optional
import secrets
import base64

class Settings(BaseSettings):
    # Основные настройки
    PROJECT_NAME: str = "WealthWhisper"
    VERSION: str = "1.0.0"
    API_V1_STR: str = "/api/v1"
    
    # База данных - читаем из переменных окружения
    DATABASE_URL: str = "postgresql+asyncpg://wealthwhisper_user:wealthwhisper123@postgres:5432/wealthwhisper"
    
    # Redis
    REDIS_URL: str = "redis://redis:6379"
    
    # Безопасность - читаем из переменных окружения
    SECRET_KEY: str = "your-super-secret-key-change-this-123456789"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    REFRESH_TOKEN_EXPIRE_DAYS: int = 7
    
    # 2FA
    TOTP_ISSUER: str = "WealthWhisper"
    TOTP_ALGORITHM: str = "SHA1"
    TOTP_DIGITS: int = 6
    TOTP_PERIOD: int = 30
    
    # CORS
    ALLOWED_ORIGINS: List[str] = [
        "http://localhost:3000",
        "http://localhost:8080",
        "http://localhost:80",
        "http://localhost"
    ]
    
    # Trusted Hosts
    ALLOWED_HOSTS: List[str] = [
        "localhost",
        "127.0.0.1"
    ]
    
    # Логирование
    LOG_LEVEL: str = "INFO"
    LOG_FILE: str = "logs/app.log"
    
    # AWS (для будущего использования)
    AWS_ACCESS_KEY_ID: Optional[str] = None
    AWS_SECRET_ACCESS_KEY: Optional[str] = None
    AWS_REGION: str = "us-east-1"
    AWS_S3_BUCKET: Optional[str] = None
    
    # Шифрование - читаем из переменных окружения
    ENCRYPTION_KEY: str = "your-encryption-key-change-this-123456789"
    
    # Rate Limiting
    RATE_LIMIT_PER_MINUTE: int = 60
    
    # Email (для уведомлений)
    SMTP_HOST: Optional[str] = None
    SMTP_PORT: int = 587
    SMTP_USER: Optional[str] = None
    SMTP_PASSWORD: Optional[str] = None
    
    class Config:
        env_file = ".env"
        case_sensitive = True

settings = Settings() 