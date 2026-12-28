from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from ...core.dependencies import get_current_user, require_admin
from ...db.session import get_db
from ...models.user import User
from ...schemas.user import UserRead
from ...services.user import UserService

router = APIRouter(prefix="/users", tags=["users"])


@router.get("/me", response_model=UserRead)
def get_me(current_user: User = Depends(get_current_user)):
    return current_user


@router.get("/", response_model=list[UserRead])
def list_users(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    _: User = Depends(require_admin),
):
    return UserService(db).list_users(skip=skip, limit=limit)
