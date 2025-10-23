from schemas.user.user_schema import UserCreateSchema
from sqlalchemy.orm import Session
from models.user.user_model import UserModel
from services.user.user_get_service import UserGetService
from crud.enum.crud_enums import SearchBy_User
from fastapi import HTTPException, status
from db.enums.roles_and_permissions import RoleEnum, PermissionsEnum
from typing import List, Union


class UserCreate:
    def __init__(self, db_s: Session, user_data: UserCreateSchema) -> None:
        self.db_s = db_s
        self.user_data = user_data

    def create(
        self,
        role: RoleEnum = RoleEnum.USER,
        default_permissions: Union[List[PermissionsEnum], None] = None,
    ):
        user = UserGetService(self.db_s).get_user(
            searchby=SearchBy_User.EMAIL, v=self.user_data.email
        )
        if user:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST, detail="user already existed."
            )
