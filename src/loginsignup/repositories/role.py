from sqlalchemy.orm import Session

from ..models.role import Role
from .base import BaseRepository


class RoleRepository(BaseRepository[Role]):
    def __init__(self, db: Session) -> None:
        super().__init__(Role, db)

    def get_by_name(self, name: str) -> Role | None:
        return self._db.query(Role).filter(Role.name == name).first()
