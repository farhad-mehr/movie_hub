from fastapi import status


class AppBaseException(Exception):

    def __init__(
        self,
        message: str,
        status_code: int = status.HTTP_400_BAD_REQUEST,
        name: str | None = None,
    ):
        self.message = message
        self.status_code = status_code
        self.name = name or self.__class__.__name__
        super().__init__(message)
