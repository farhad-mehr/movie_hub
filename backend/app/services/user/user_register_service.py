from schemas.user.user_schema import UserCreateSchema
from sqlalchemy.orm import Session
from models.user.user_model import UserModel
from services.user.user_get_service import UserGetService
from crud.enum.crud_enums import SearchBy_User
from fastapi import HTTPException, status
from crud.user.user_read_crud import UserRead


class UserRegister:
    def __init__(self, db_s: Session, user_claims: UserCreateSchema) -> None:
        self.db_s = db_s
        self.user_claims = user_claims

    def register(self):
        if UserRead(self.db_s).get_one(
            search_by=UserRead.SearchBy.EMAIL, value=self.user_claims.email
        ):
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST, detail="user already exist."
            )
