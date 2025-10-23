from schemas.user.user_schema import UserCreateSchema
from sqlalchemy.orm import Session
from services.user.user_get_service import UserGetService
from crud.enum.crud_enums import SearchBy_User
from fastapi import HTTPException, status
from db.enums.roles_and_permissions import RoleEnum, PermissionsEnum
from services.pbac.role_create_service import RoleCreateService
from crud.user.user_write_crud import UserWrite
from services.pbac.permission_create_service import PermissionCreateService
from typing import List


class UserCreate:
    def __init__(self, db_s: Session, user_data: UserCreateSchema) -> None:
        self.db_s = db_s
        self.user_data = user_data
        self.user_write = UserWrite(db_s)

    def create(
        self,
        default_permissions: List[PermissionsEnum],
        role: RoleEnum = RoleEnum.USER,
        commit: bool = True,
    ):
        user = UserGetService(self.db_s).get_user(
            searchby=SearchBy_User.EMAIL, v=self.user_data.email
        )
        if user:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST, detail="user already existed."
            )
        r = RoleCreateService(self.db_s).create(role_type=role, commit_it=False)
        a = self.user_data.model_dump()
        a["role"] = r

        if len(default_permissions) != 0:
            ps = PermissionCreateService(self.db_s).create(
                permissions=default_permissions
            )
            a["permissions"] = ps
        return self.user_write.create(a, commit)
