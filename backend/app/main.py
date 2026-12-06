from fastapi import FastAPI

from app.routers.health import router as health_router
from app.routers.number_pool import router as number_pool_router

app = FastAPI(title="Phonebook API")

app.include_router(health_router)
app.include_router(number_pool_router)
