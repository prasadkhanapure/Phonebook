from typing import Annotated

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.number_pool import (
    NumberPoolCreate,
    NumberPoolResponse,
    NumberPoolUpdate,
)
from app.services import number_pool as number_pool_service

router = APIRouter(prefix="/number-pools", tags=["Number Pools"])


@router.post("", status_code=201, response_model=NumberPoolResponse)
def create_number_pool(
    payload: NumberPoolCreate, db: Annotated[Session, Depends(get_db)]
):
    return number_pool_service.create_number_pool(db, payload)


@router.get("", response_model=list[NumberPoolResponse])
def get_number_pools(db: Annotated[Session, Depends(get_db)]):
    return number_pool_service.get_number_pools(db)


@router.get("/{pool_id}", response_model=NumberPoolResponse)
def get_number_pool(db: Annotated[Session, Depends(get_db)], pool_id: int):
    return number_pool_service.get_number_pool(db, pool_id)


@router.put("/{pool_id}", response_model=NumberPoolResponse)
def update_number_pool(
    db: Annotated[Session, Depends(get_db)], pool_id: int, payload: NumberPoolUpdate
):
    return number_pool_service.update_number_pool(db, pool_id, payload)


@router.delete("/{pool_id}")
def delete_number_pool(db: Annotated[Session, Depends(get_db)], pool_id: int):
    return number_pool_service.delete_number_pool(db, pool_id)
