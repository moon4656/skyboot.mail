from datetime import timedelta
from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session

import crud, schemas, auth
from core.config import settings
from deps import get_db

router = APIRouter()


@router.post("/register", response_model=schemas.UserPublic, status_code=status.HTTP_201_CREATED)
def register_user(user: schemas.UserCreate, db: Session = Depends(get_db)):
    """
    새로운 사용자를 등록합니다.

    Args:
        user (schemas.UserCreate): 등록할 사용자 정보 (이메일, 비밀번호)
        db (Session, optional): 데이터베이스 세션. Defaults to Depends(get_db).

    Raises:
        HTTPException: 이미 존재하는 이메일일 경우 400 에러 발생

    Returns:
        schemas.UserPublic: 생성된 사용자 정보
    """
    db_user = crud.get_user_by_email(db, email=user.email)
    if db_user:
        raise HTTPException(status_code=400, detail="Email already registered")
    hashed_password = auth.get_password_hash(user.password)
    return crud.create_user(db=db, user=user, hashed_password=hashed_password)


@router.post("/login", response_model=schemas.Token)
def login_for_access_token(
    db: Session = Depends(get_db), form_data: OAuth2PasswordRequestForm = Depends()
):
    """
    로그인하고 access token과 refresh token을 발급합니다.

    Args:
        db (Session, optional): 데이터베이스 세션. Defaults to Depends(get_db).
        form_data (OAuth2PasswordRequestForm, optional): 로그인 폼 데이터 (username, password). Defaults to Depends().

    Raises:
        HTTPException: 이메일 또는 비밀번호가 잘못된 경우 401 에러 발생

    Returns:
        schemas.Token: access token, refresh token, token type
    """
    user = crud.get_user_by_email(db, email=form_data.username)
    if not user or not crud.verify_password(form_data.password, user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    access_token = auth.create_access_token(subject=user.user_uuid)
    refresh_token = auth.create_refresh_token(subject=user.user_uuid)
    
    crud.create_refresh_token(db, token=refresh_token, user_uuid=user.user_uuid)

    return {"access_token": access_token, "refresh_token": refresh_token, "token_type": "bearer"}


@router.post("/refresh", response_model=schemas.Token)
def refresh_token(refresh_token: schemas.RefreshToken, db: Session = Depends(get_db)):
    """
    Refresh token을 사용하여 새로운 access token을 발급합니다.

    Args:
        refresh_token (schemas.RefreshToken): refresh token
        db (Session, optional): 데이터베이스 세션. Defaults to Depends(get_db).

    Raises:
        HTTPException: refresh token이 유효하지 않은 경우 401 에러 발생

    Returns:
        schemas.Token: 새로운 access token, refresh token, token type
    """
    user = crud.get_user_by_refresh_token(db, refresh_token=refresh_token.refresh_token)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid refresh token",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    access_token = auth.create_access_token(subject=user.user_uuid)
    new_refresh_token = auth.create_refresh_token(subject=user.user_uuid)

    crud.create_refresh_token(db, token=new_refresh_token, user_uuid=user.user_uuid)

    return {"access_token": access_token, "refresh_token": new_refresh_token, "token_type": "bearer"}