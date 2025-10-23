from sqlalchemy.orm import Session
from typing import Union
from fastapi import HTTPException, status
from sqlalchemy.exc import SQLAlchemyError
from crud.enum.crud_enums import SearchBy_Role
from crud.role.role_read_crud import RoleRead


class RoleGetService:
    def __init__(self, db_s: Session) -> None:
        self.db_s = db_s
        self.role_get = RoleRead(db_s)

    def get_role(self, searchby: SearchBy_Role, v: Union[str, int]):
        try:
            role = self.role_get.get_one(search_by=searchby, value=v)
            if not role:
                raise HTTPException(
                    status_code=status.HTTP_404_NOT_FOUND,
                    detail="role not found.",
                )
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

    # def get_all(self):
    #     try:
    #         permissions = self.permission_get.get_all()
    #         if not permissions:
    #             raise HTTPException(
    #                 status_code=status.HTTP_404_NOT_FOUND,
    #                 detail="permissions not found.",
    #             )
    #         return permissions
    #     except SQLAlchemyError as e:
    #         raise HTTPException(
    #             status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
    #             detail=f"Database error occurred: {str(e)}",
    #         )

    #     except Exception as e:
    #         raise HTTPException(
    #             status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
    #             detail=f"Unexpected error: {str(e)}",
    #         )
