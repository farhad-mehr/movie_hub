from models.user.user_model import UserModel
from crud.base.base_read_crud import BaseRead
from sqlalchemy.orm import Session
from crud.enum.crud_enums import SearchBy_User


class UserRead(BaseRead[UserModel, SearchBy_User]):
    SearchBy = SearchBy_User

    def __init__(self, db_s: Session):
        super().__init__(UserModel, db_s)
