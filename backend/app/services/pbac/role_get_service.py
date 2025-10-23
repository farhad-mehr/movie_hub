from sqlalchemy.orm import Session
from typing import Union
from crud.permission.permission_read_crud import PermissionRead
from fastapi import HTTPException, status
from sqlalchemy.exc import SQLAlchemyError
from crud.enum.crud_enums import SearchBy_Permission


class PermissionGetService:
    def __init__(self, db_s: Session) -> None:
        self.db_s = db_s
        self.permission_get = PermissionRead(db_s)

    def get_permission(self, searchby: SearchBy_Permission, v: Union[str, int]):
        try:
            permission = self.permission_get.get_one(search_by=searchby, value=v)
            if not permission:
                raise HTTPException(
                    status_code=status.HTTP_404_NOT_FOUND,
                    detail="permission not found.",
                )
            return permission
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

    def get_all(self):
        try:
            permissions = self.permission_get.get_all()
            if not permissions:
                raise HTTPException(
                    status_code=status.HTTP_404_NOT_FOUND,
                    detail="permissions not found.",
                )
            return permissions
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
