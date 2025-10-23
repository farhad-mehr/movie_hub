from sqlalchemy.orm import Session
from typing import Union
from crud.user.user_read_crud import UserRead
from fastapi import HTTPException, status
from sqlalchemy.exc import SQLAlchemyError
from crud.enum.crud_enums import SearchBy_User
from db.enums.roles_and_permissions import RoleEnum


class UserGetService:
    def __init__(self, db_s: Session) -> None:
        self.db_s = db_s
        self.user_get = UserRead(db_s)

    def get_user(self, searchby: SearchBy_User, v: Union[str, int]):
        try:
            user = self.user_get.get_one(search_by=searchby, value=v)
            if not user:
                raise HTTPException(
                    status_code=status.HTTP_404_NOT_FOUND, detail="user not found."
                )
            return user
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
            users = self.user_get.get_all()
            if not users:
                raise HTTPException(
                    status_code=status.HTTP_404_NOT_FOUND, detail="user not found."
                )
            return users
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

    def get_all_by_role(self, role: RoleEnum):
        try:
            users = self.user_get.get_users_by_role(role)

            return users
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
