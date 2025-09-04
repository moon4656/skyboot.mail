from typing import Optional
from pydantic_settings import BaseSettings
from pydantic import ConfigDict


class Settings(BaseSettings):
    """
    애플리케이션 설정을 관리하는 클래스.
    환경 변수에서 값을 읽어옵니다.
    """
    # 데이터베이스 설정
    DATABASE_URL: str = "sqlite:///./skyboot_mail.db"
    
    # JWT 설정
    SECRET_KEY: str = "your-secret-key-here-change-this-in-production"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 1440  # 24시간
    REFRESH_TOKEN_EXPIRE_DAYS: int = 7  # 7일
    
    # SMTP 설정
    SMTP_HOST: str = "localhost"
    SMTP_PORT: int = 25
    SMTP_USER: Optional[str] = None
    SMTP_PASSWORD: Optional[str] = None
    
    # 애플리케이션 설정
    PROJECT_NAME: str = "Skyboot Mail MVP"
    VERSION: str = "1.0.0"
    DEBUG: bool = True
    
    model_config = ConfigDict(
        env_file=".env",
        case_sensitive=True,
        extra="allow"
    )


# 전역 설정 인스턴스
settings = Settings()