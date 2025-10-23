from typing import Generic, TypeVar, Type, Dict, Any
from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError, IntegrityError
from core.exceptions.db_exceptions import DatabaseException

ModelType = TypeVar("ModelType")


class BaseWrite(Generic[ModelType]):
    def __init__(self, model_class: Type[ModelType], db_s: Session) -> None:
        self.model_class = model_class
        self.db_s = db_s

    def create(self, data: Dict[Any, Any], commit: bool = True) -> ModelType:
        try:
            obj = self.model_class(**data)
            self.db_s.add(obj)
            if commit:
                self.db_s.commit()
                self.db_s.refresh(obj)
            return obj
        except IntegrityError as e:
            self.db_s.rollback()
            # logger.error(f"Integrity error while creating {self.model_class.__name__}: {e}")
            raise DatabaseException("Integrity constraint violated")

        except SQLAlchemyError as e:
            self.db_s.rollback()
            # logger.exception(f"SQLAlchemy error in {self.model_class.__name__}: {e}")
            raise DatabaseException("Database operation failed")

        except Exception as e:
            self.db_s.rollback()
            # logger.exception(f"Unexpected error in create() for {self.model_class.__name__}: {e}")
            raise DatabaseException("Unexpected error occurred during creation")
