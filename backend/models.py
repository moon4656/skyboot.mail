from sqlalchemy import Column, Integer, String, Boolean, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from database import Base
import uuid

class User(Base):
    """
    사용자 정보를 저장하는 SQLAlchemy 모델.
    """
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True, comment="사용자 고유 ID")
    user_uuid = Column(String, unique=True, index=True, nullable=False, comment="사용자 UUID")
    email = Column(String, unique=True, index=True, nullable=False, comment="이메일 주소")
    hashed_password = Column(String, nullable=False, comment="해시된 비밀번호")
    is_active = Column(Boolean, default=True, comment="활성 사용자 여부")
    created_at = Column(DateTime(timezone=True), server_default=func.now(), comment="생성 일시")

    tokens = relationship("Token", back_populates="user")


class Token(Base):
    """
    JWT 리프레시 토큰을 저장하는 SQLAlchemy 모델.
    """
    __tablename__ = "tokens"

    id = Column(Integer, primary_key=True, index=True, comment="토큰 고유 ID")
    user_uuid = Column(String, ForeignKey("users.user_uuid"), nullable=False, comment="사용자 UUID")
    refresh_token = Column(String, unique=True, index=True, nullable=False, comment="리프레시 토큰")
    created_at = Column(DateTime(timezone=True), server_default=func.now(), comment="생성 일시")

    user = relationship("User", back_populates="tokens")