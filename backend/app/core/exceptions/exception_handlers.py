# app/core/exceptions/handlers.py
from fastapi import Request
from fastapi.responses import JSONResponse
from .base import AppBaseException
from typing import Callable, Awaitable


def create_exception_handler() -> (
    Callable[[Request, AppBaseException], Awaitable[JSONResponse]]
):
    async def exception_handler(
        request: Request, exc: AppBaseException
    ) -> JSONResponse:
        return JSONResponse(
            status_code=exc.status_code,
            content={
                "error": {
                    "type": exc.name,
                    "message": exc.message,
                    "path": str(request.url),
                }
            },
        )

    return exception_handler
