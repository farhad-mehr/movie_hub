from fastapi import status
from .base import AppBaseException


class UserNotFoundError(AppBaseException):
    def __init__(self, user_id: int):
        super().__init__(
            message=f"User with ID {user_id} not found",
            status_code=status.HTTP_404_NOT_FOUND,
        )


class InvalidTokenError(AppBaseException):
    def __init__(self):
        super().__init__(
            message="The provided authentication token is invalid",
            status_code=status.HTTP_401_UNAUTHORIZED,
        )


class InvalidCredentialsException(AppBaseException):
    def __init__(self):
        super().__init__("Invalid username or password", status_code=401)


class TokenExpiredException(AppBaseException):
    def __init__(self):
        super().__init__("Token has expired", status_code=403)
