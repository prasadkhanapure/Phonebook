from fastapi import FastAPI

from app.exception_handlers import (
    duplicate_pool_name_handler,
    number_pool_not_empty_error,
    number_pool_not_found_handler,
)
from app.exceptions import (
    DuplicatePoolNameError,
    NumberPoolNotEmptyError,
    NumberPoolNotFoundError,
)
from app.routers.health import router as health_router
from app.routers.number_pool import router as number_pool_router

app = FastAPI(title="Phonebook API")

app.add_exception_handler(
    NumberPoolNotFoundError,
    number_pool_not_found_handler
)

app.add_exception_handler(
    DuplicatePoolNameError,
    duplicate_pool_name_handler
)

app.add_exception_handler(
    NumberPoolNotEmptyError,
    number_pool_not_empty_error
)

app.include_router(health_router)
app.include_router(number_pool_router)
