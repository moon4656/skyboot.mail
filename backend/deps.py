from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from jose import JWTError, jwt
from sqlalchemy.orm import Session

from database import get_db
from config import settings
import crud
import models
import schemas

# OAuth2PasswordBearer는 /token 엔드포인트에서 토큰을 가져옴을 의미합니다.
# 실제로는 /auth/login 엔드포인트를 사용할 것이지만, FastAPI의 표준 방식입니다.
reusable_oauth2 = OAuth2PasswordBearer(tokenUrl="/auth/login")


def get_current_user(
    db: Session = Depends(get_db), token: str = Depends(reusable_oauth2)
) -> models.User:
    """
    JWT 토큰을 검증하고 현재 사용자를 반환하는 의존성 함수.

    Args:
        db: 데이터베이스 세션.
        token: HTTP 요청 헤더의 Bearer 토큰.

    Raises:
        HTTPException: 토큰이 유효하지 않거나 사용자가 없는 경우.

    Returns:
        인증된 사용자 모델 객체.
    """
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    try:
        payload = jwt.decode(
            token, settings.SECRET_KEY, algorithms=["HS256"]
        )
        user_uuid: str = payload.get("sub")
        if user_uuid is None:
            raise credentials_exception
        token_data = schemas.TokenPayload(sub=user_uuid)
    except JWTError:
        raise credentials_exception

    user = crud.get_user_by_uuid(db, user_uuid=token_data.sub)
    if user is None:
        raise credentials_exception
    return user