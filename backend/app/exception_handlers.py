from fastapi import Request
from fastapi.responses import JSONResponse

from app.exceptions import (
    DuplicatePoolNameError,
    NumberPoolNotEmptyError,
    NumberPoolNotFoundError,
)


async def number_pool_not_found_handler(
    request: Request, exc: NumberPoolNotFoundError
) -> JSONResponse:
    return JSONResponse(status_code=404, content={"detail": str(exc)})


async def duplicate_pool_name_handler(
    request: Request, exc: DuplicatePoolNameError
) -> JSONResponse:

    return JSONResponse(status_code=409, content={"detail": str(exc)})


async def number_pool_not_empty_error(
    request: Request, exc: NumberPoolNotEmptyError
) -> JSONResponse:

    return JSONResponse(status_code=422, content={"detail": str(exc)})
