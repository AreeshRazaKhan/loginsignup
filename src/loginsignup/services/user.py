from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from ..models.user import User
from ..repositories.user import UserRepository


class UserService:
    def __init__(self, db: Session) -> None:
        self._users = UserRepository(db)

    def get_by_id(self, user_id: int) -> User:
        user = self._users.get(user_id)
        if not user:
            raise HTTPException(status.HTTP_404_NOT_FOUND, detail="User not found")
        return user

    def list_users(self, skip: int = 0, limit: int = 100) -> list[User]:
        return self._users.get_all(skip=skip, limit=limit)
