from core.exceptions.base import AppBaseException
from fastapi import status


class DatabaseException(AppBaseException):
    def __init__(self, message: str = "Database operation failed"):
        super().__init__(message, status_code=status.HTTP_500_INTERNAL_SERVER_ERROR)
