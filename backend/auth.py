from datetime import datetime, timedelta
from typing import Optional

from jose import JWTError, jwt
from passlib.context import CryptContext

from config import settings
import schemas

# 비밀번호 해싱을 위한 컨텍스트 설정
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

ALGORITHM = "HS256"


def verify_password(plain_password: str, hashed_password: str) -> bool:
    """
    입력된 비밀번호와 해시된 비밀번호를 비교합니다.

    Args:
        plain_password: 사용자가 입력한 비밀번호.
        hashed_password: 데이터베이스에 저장된 해시된 비밀번호.

    Returns:
        비밀번호가 일치하면 True, 그렇지 않으면 False.
    """
    return pwd_context.verify(plain_password, hashed_password)


def get_password_hash(password: str) -> str:
    """
    비밀번호를 해시 처리합니다.

    Args:
        password: 해시할 비밀번호.

    Returns:
        해시된 비밀번호 문자열.
    """
    return pwd_context.hash(password)


def create_access_token(subject: str) -> str:
    """
    Access Token을 생성합니다.

    Args:
        subject: 토큰의 주체 (사용자 UUID).

    Returns:
        생성된 Access Token 문자열.
    """
    expire = datetime.utcnow() + timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode = {"exp": expire, "sub": str(subject)}
    encoded_jwt = jwt.encode(to_encode, settings.SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt


def create_refresh_token(subject: str) -> str:
    """
    Refresh Token을 생성합니다.

    Args:
        subject: 토큰의 주체 (사용자 UUID).

    Returns:
        생성된 Refresh Token 문자열.
    """
    expire = datetime.utcnow() + timedelta(days=settings.REFRESH_TOKEN_EXPIRE_DAYS)
    to_encode = {"exp": expire, "sub": str(subject)}
    encoded_jwt = jwt.encode(to_encode, settings.SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt


def verify_token(token: str) -> Optional[str]:
    """
    JWT 토큰을 검증하고 사용자 UUID를 반환합니다.

    Args:
        token: 검증할 JWT 토큰.

    Returns:
        토큰이 유효하면 사용자 UUID, 그렇지 않으면 None.
    """
    try:
        payload = jwt.decode(token, settings.SECRET_KEY, algorithms=[ALGORITHM])
        user_uuid: str = payload.get("sub")
        if user_uuid is None:
            return None
        return user_uuid
    except JWTError:
        return None