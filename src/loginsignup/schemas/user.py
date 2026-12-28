import uuid
from datetime import datetime

from pydantic import BaseModel, EmailStr, field_validator

from .role import RoleRead


class UserCreate(BaseModel):
    email: EmailStr
    username: str
    password: str
    role_id: uuid.UUID | None = None  # None → defaults to "user" role in AuthService

    @field_validator("username")
    @classmethod
    def username_valid(cls, v: str) -> str:
        if not v.strip():
            raise ValueError("Username cannot be blank")
        if len(v) < 3:
            raise ValueError("Username must be at least 3 characters")
        return v.strip()

    @field_validator("password")
    @classmethod
    def password_strength(cls, v: str) -> str:
        if len(v) < 8:
            raise ValueError("Password must be at least 8 characters")
        return v


class UserRead(BaseModel):
    id: uuid.UUID
    email: EmailStr
    username: str
    is_active: bool
    role: RoleRead
    created_at: datetime

    model_config = {"from_attributes": True}
