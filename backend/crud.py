from sqlalchemy.orm import Session
from datetime import datetime
from passlib.context import CryptContext
import uuid

import models
import schemas

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def get_user_by_email(db: Session, email: str) -> models.User:
    """
    이메일로 사용자를 조회합니다.

    Args:
        db: 데이터베이스 세션.
        email: 조회할 사용자 이메일.

    Returns:
        조회된 사용자 모델 객체.
    """
    return db.query(models.User).filter(models.User.email == email).first()

def get_user_by_uuid(db: Session, user_uuid: str) -> models.User:
    """
    UUID로 사용자를 조회합니다.

    Args:
        db: 데이터베이스 세션.
        user_uuid: 조회할 사용자 UUID.

    Returns:
        조회된 사용자 모델 객체.
    """
    return db.query(models.User).filter(models.User.user_uuid == user_uuid).first()


def verify_password(plain_password: str, hashed_password: str) -> bool:
    """
    평문 비밀번호와 해시된 비밀번호를 비교합니다.

    Args:
        plain_password: 평문 비밀번호.
        hashed_password: 해시된 비밀번호.

    Returns:
        비밀번호 일치 여부.
    """
    return pwd_context.verify(plain_password, hashed_password)


def create_user(db: Session, user: schemas.UserCreate, hashed_password: str) -> models.User:
    """
    새로운 사용자를 생성합니다.

    Args:
        db: 데이터베이스 세션.
        user: 생성할 사용자 정보 (Pydantic 스키마).
        hashed_password: 해시된 비밀번호.

    Returns:
        생성된 사용자 모델 객체.
    """
    user_uuid = str(uuid.uuid4())
    db_user = models.User(
        user_uuid=user_uuid,
        email=user.email, 
        hashed_password=hashed_password
    )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

def create_refresh_token(db: Session, token: str, user_uuid: str) -> models.Token:
    """
    새로운 리프레시 토큰을 생성합니다.

    Args:
        db: 데이터베이스 세션.
        token: 리프레시 토큰 문자열.
        user_uuid: 토큰을 소유할 사용자 UUID.

    Returns:
        생성된 토큰 모델 객체.
    """
    db_token = models.Token(
        user_uuid=user_uuid,
        refresh_token=token
    )
    db.add(db_token)
    db.commit()
    db.refresh(db_token)
    return db_token

def get_refresh_token(db: Session, refresh_token: str) -> models.Token:
    """
    리프레시 토큰으로 토큰 정보를 조회합니다.

    Args:
        db: 데이터베이스 세션.
        refresh_token: 조회할 리프레시 토큰.

    Returns:
        조회된 토큰 모델 객체.
    """
    return db.query(models.Token).filter(models.Token.refresh_token == refresh_token).first()


def get_user_by_refresh_token(db: Session, refresh_token: str) -> models.User:
    """
    리프레시 토큰으로 사용자를 조회합니다.

    Args:
        db: 데이터베이스 세션.
        refresh_token: 리프레시 토큰.

    Returns:
        조회된 사용자 모델 객체.
    """
    token = get_refresh_token(db, refresh_token)
    if token:
        return get_user_by_uuid(db, token.user_uuid)
    return None