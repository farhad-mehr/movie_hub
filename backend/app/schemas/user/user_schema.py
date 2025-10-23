from pydantic import BaseModel, EmailStr, Field
import re


class UserCreateSchema(BaseModel):
    first_name: str = Field(..., min_length=2, max_length=50)
    last_name: str = Field(..., min_length=2, max_length=50)
    user_name: str = Field(..., min_length=4, max_length=25)

    email: EmailStr
    password: str = Field(
        ...,
        min_length=10,
        max_length=40,
        pattern=re.compile(
            r"^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[@$!%*?&#^])[A-Za-z\d@$!%*?&#^]+$"
        ),
    )
