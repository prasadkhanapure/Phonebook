from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session

from app.database import get_db

router = APIRouter(prefix="/health", tags=["Number Pools"])


@router.get("")
def health_check(db: Annotated[Session, Depends(get_db)]):

    try:
        db.execute(text("SELECT 1"))
        return {"status": "healthy", "database": "connected"}
    except SQLAlchemyError as error:
        raise HTTPException(status_code=503, detail="Database unavailable") from error
