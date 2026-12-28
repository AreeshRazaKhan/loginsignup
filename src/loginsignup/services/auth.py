from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from ..core.security import create_access_token, hash_password, verify_password
from ..models.user import User
from ..repositories.role import RoleRepository
from ..repositories.user import UserRepository
from ..schemas.auth import Token
from ..schemas.user import UserCreate


class AuthService:
    def __init__(self, db: Session) -> None:
        self._users = UserRepository(db)
        self._roles = RoleRepository(db)

    def signup(self, data: UserCreate) -> User:
        if self._users.get_by_email(data.email):
            raise HTTPException(status.HTTP_409_CONFLICT, detail="Email already registered")
        if self._users.get_by_username(data.username):
            raise HTTPException(status.HTTP_409_CONFLICT, detail="Username already taken")

        if data.role_id is not None:
            role = self._roles.get(data.role_id)
            if not role:
                raise HTTPException(status.HTTP_400_BAD_REQUEST, detail="Invalid role_id")
            role_id = data.role_id
        else:
            default_role = self._roles.get_by_name("user")
            if not default_role:
                raise HTTPException(status.HTTP_500_INTERNAL_SERVER_ERROR, detail="Default role not found")
            role_id = default_role.id

        user = User(
            email=data.email,
            username=data.username,
            hashed_password=hash_password(data.password),
            role_id=role_id,
        )
        return self._users.save(user)

    def login(self, email: str, password: str) -> Token:
        user = self._users.get_by_email(email)
        if not user or not verify_password(password, user.hashed_password):
            raise HTTPException(
                status.HTTP_401_UNAUTHORIZED,
                detail="Invalid credentials",
                headers={"WWW-Authenticate": "Bearer"},
            )
        if not user.is_active:
            raise HTTPException(status.HTTP_403_FORBIDDEN, detail="Account is disabled")

        return Token(access_token=create_access_token(user.id))
