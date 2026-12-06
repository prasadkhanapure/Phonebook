from fastapi import HTTPException
from sqlalchemy import select
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session

from app.models.number_pool import NumberPool
from app.schemas.number_pool import NumberPoolCreate, NumberPoolUpdate


def create_number_pool(db: Session, payload: NumberPoolCreate) -> NumberPool:

    new_pool = NumberPool(name=payload.name, description=payload.description)

    try:
        db.add(new_pool)
        db.commit()
    except SQLAlchemyError:
        db.rollback()
        raise

    db.refresh(new_pool)
    return new_pool


def get_number_pools(db: Session):
    statement = select(NumberPool).order_by(NumberPool.pool_id)
    number_pools = db.scalars(statement).all()
    return number_pools


def get_number_pool(db: Session, pool_id: int):
    # statement = select(NumberPool).where(NumberPool.pool_id == pool_id)
    # number_pool = db.scalar(statement).first()
    number_pool = db.get(NumberPool, pool_id)

    if number_pool is None:
        raise HTTPException(status_code=404, detail="Number Pool not found!")

    return number_pool


def update_number_pool(db: Session, pool_id: int, payload: NumberPoolUpdate):

    number_pool = get_number_pool(db, pool_id)
    number_pool.name = payload.name
    number_pool.description = payload.description

    try:
        db.commit()

    except SQLAlchemyError:
        db.rollback()
        raise HTTPException(status_code=500, detail="Unable to delete Number Pool")

    db.refresh(number_pool)
    return number_pool


def delete_number_pool(db: Session, pool_id: int):

    try:
        number_pool = db.get(NumberPool, pool_id)

        if number_pool is None:
            raise HTTPException(status_code=404, detail="Number Pool not found!")

        db.delete(number_pool)
        db.commit()

    except SQLAlchemyError:
        db.rollback()
        raise HTTPException(status_code=500, detail="Unable to delete Number Pool")

    return {"message": f"Pool ID {pool_id}: {number_pool.name} deleted successfully"}
