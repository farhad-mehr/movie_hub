from models.user.user_model import UserModel
from crud.base.base_read_crud import BaseRead
from sqlalchemy.orm import Session
from crud.enum.crud_enums import SearchBy_User
from db.enums.roles_and_permissions import RoleEnum
from models.pbac.role_model import RoleModel
from sqlalchemy.exc import SQLAlchemyError


class UserRead(BaseRead[UserModel, SearchBy_User]):
    SearchBy = SearchBy_User

    def __init__(self, db_s: Session):
        self.db_s = db_s
        super().__init__(UserModel, db_s)

    def get_users_by_role(self, role: RoleEnum):
        try:
            users = (
                self.db_s.query(UserModel)
                .join(UserModel.role)
                .filter(RoleModel.name == role)
                .all()
            )
            return users

        except SQLAlchemyError as e:
            raise e
        except Exception as e:
            print(f"Unexpected error: {e}")
            raise e
