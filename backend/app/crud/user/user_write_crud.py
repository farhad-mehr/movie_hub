from models.user.user_model import UserModel
from crud.base.base_write_crud import BaseWrite
from sqlalchemy.orm import Session


class UserWrite(BaseWrite[UserModel]):
    def __init__(self, db_s: Session):
        super().__init__(UserModel, db_s)
