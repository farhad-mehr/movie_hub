from sqlalchemy.orm import Session
from crud.enum.crud_enums import SearchBy_Role
from fastapi import HTTPException, status
from db.enums.roles_and_permissions import RoleEnum, role_permission_mapper
from crud.role.role_read_crud import RoleRead
from crud.role.role_write_crud import RoleWrite
from sqlalchemy.exc import SQLAlchemyError
from services.pbac.permission_create_service import PermissionCreateService


class RoleCreateService:
    def __init__(self, db_s: Session) -> None:
        self.db_s = db_s
        self.role_read = RoleRead(db_s)
        self.role_write = RoleWrite(db_s)

    def create(self, role_type: RoleEnum, commit_it: bool = True):
        try:
            role = self.role_read.get_one(
                search_by=SearchBy_Role.ROLENAME,
                value=role_type,
            )
            if role:
                return role
            pers_for_role = PermissionCreateService(self.db_s).create(
                role_permission_mapper[role_type], commit_it
            )
            role = self.role_write.create({"name": role_type}, commit=commit_it)
            role.permissions = pers_for_role
            return role
        except SQLAlchemyError as e:
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail=f"Database error occurred: {str(e)}",
            )

        except Exception as e:
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail=f"Unexpected error: {str(e)}",
            )
