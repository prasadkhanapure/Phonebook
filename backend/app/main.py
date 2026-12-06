from fastapi import Depends, FastAPI, HTTPException
from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session

from app.database import get_db

app = FastAPI(title="Phonebook API")


@app.get("/health")
def health_check(db: Session = Depends(get_db)):

    try:
        db.execute(text("SELECT 1"))
        return {"status": "healthy", "database": "connected"}
    except SQLAlchemyError as error:
        raise HTTPException(status_code=503, detail="Database unavailable") from error
