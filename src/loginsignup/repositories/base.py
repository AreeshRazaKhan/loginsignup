import uuid
from typing import Generic, TypeVar, Type

from sqlalchemy.orm import Session

from ..db.base import Base

ModelType = TypeVar("ModelType", bound=Base)


class BaseRepository(Generic[ModelType]):
    def __init__(self, model: Type[ModelType], db: Session) -> None:
        self._model = model
        self._db = db

    def get(self, id: uuid.UUID) -> ModelType | None:
        return self._db.get(self._model, id)

    def get_all(self, skip: int = 0, limit: int = 100) -> list[ModelType]:
        return self._db.query(self._model).offset(skip).limit(limit).all()

    def save(self, obj: ModelType) -> ModelType:
        self._db.add(obj)
        self._db.commit()
        self._db.refresh(obj)
        return obj

    def delete(self, id: uuid.UUID) -> bool:
        obj = self.get(id)
        if obj is None:
            return False
        self._db.delete(obj)
        self._db.commit()
        return True
