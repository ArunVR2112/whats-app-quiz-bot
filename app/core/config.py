"""
Configuration settings using pydantic-settings
"""
from pydantic_settings import BaseSettings
from typing import Optional


class Settings(BaseSettings):
    """Application settings loaded from environment variables"""
    
    # App settings
    APP_NAME: str = "WhatsApp Quiz Bot"
    APP_VERSION: str = "1.0.0"
    DEBUG: bool = False
    LOG_LEVEL: str = "INFO"
    
    # Database settings
    DATABASE_URL: str 
    
    # Twilio settings
    TWILIO_ACCOUNT_SID: str
    TWILIO_AUTH_TOKEN: str
    TWILIO_WHATSAPP_NUMBER: str  # Your Twilio WhatsApp number (e.g., +1234567890)
    
    # OpenAI settings
    OPENAI_API_KEY: str

    # Gemini settings
    GEMINI_API_KEY: str
    # Server settings
    HOST: str = "0.0.0.0"
    PORT: int = 8000
    
    # Optional settings
    REDIS_URL: Optional[str] = None
    JWT_SECRET: Optional[str] = None
    
    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"
        case_sensitive = True


# Create settings instance
settings = Settings()
