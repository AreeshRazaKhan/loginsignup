from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from ...db.session import get_db
from ...repositories.role import RoleRepository
from ...schemas.role import RoleRead

router = APIRouter(prefix="/roles", tags=["roles"])


@router.get("/", response_model=list[RoleRead])
def list_roles(db: Session = Depends(get_db)):
    return RoleRepository(db).get_all()
