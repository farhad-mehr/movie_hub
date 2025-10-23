from typing import Generic, TypeVar, Type, Union, Optional, List
from sqlalchemy.orm import Session
from enum import Enum
from sqlalchemy.exc import SQLAlchemyError

ModelType = TypeVar("ModelType")
SearchType = TypeVar("SearchType", bound=Enum)


class BaseRead(Generic[ModelType, SearchType]):
    def __init__(self, model_class: Type[ModelType], db_s: Session) -> None:
        self.model_class = model_class
        self.db_s = db_s

    def get_one(
        self, search_by: SearchType, value: Union[int, str]
    ) -> Optional[ModelType]:
        if not hasattr(self.model_class, search_by.value):
            raise ValueError(
                f"Model {self.model_class.__name__} has no column '{search_by.value}'"
            )

        column = getattr(self.model_class, search_by.value)
        try:
            req_obj = self.db_s.query(self.model_class).filter(column == value).first()
            return req_obj

        except SQLAlchemyError as e:
            raise e
        except Exception as e:
            print(f"Unexpected error: {e}")
            raise e

    def get_all(self) -> List[ModelType]:

        try:
            req_objs = self.db_s.query(self.model_class).all()
            return req_objs

        except SQLAlchemyError as e:
            raise e
        except Exception as e:
            print(f"Unexpected error: {e}")
            raise e
