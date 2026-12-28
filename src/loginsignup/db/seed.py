from .session import SessionLocal
from ..models.role import Role


def seed_roles() -> None:
    db = SessionLocal()
    try:
        for name in ("admin", "user"):
            if not db.query(Role).filter(Role.name == name).first():
                db.add(Role(name=name))
        db.commit()
    finally:
        db.close()
