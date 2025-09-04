from pydantic import BaseModel, EmailStr
from typing import Optional
import uuid

# User schemas
class UserBase(BaseModel):
    email: EmailStr

class UserCreate(UserBase):
    password: str

class UserInDB(UserBase):
    id: int
    user_uuid: str
    is_active: bool

    class Config:
        from_attributes = True

class UserPublic(UserBase):
    user_uuid: str

    class Config:
        from_attributes = True


# Token schemas
class Token(BaseModel):
    access_token: str
    refresh_token: str
    token_type: str = "bearer"

class TokenPayload(BaseModel):
    sub: Optional[str] = None


# Refresh Token schema
class RefreshToken(BaseModel):
    refresh_token: str


# Mail schemas
class MailSend(BaseModel):
    recipient: EmailStr
    subject: str
    body: str