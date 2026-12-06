from datetime import datetime

from sqlalchemy import BigInteger, DateTime, ForeignKey, Integer, String, func
from sqlalchemy.orm import Mapped, mapped_column

from app.database import Base


class AuditHistory(Base):
    __tablename__ = "audit_history"

    audit_id: Mapped[int] = mapped_column(BigInteger, primary_key=True, nullable=False)
    phone_number_id: Mapped[int] = mapped_column(
        BigInteger, ForeignKey("phone_numbers.phone_number_id"), nullable=False
    )
    performed_by: Mapped[int | None] = mapped_column(
        Integer, ForeignKey("users.user_id"), nullable=True
    )
    previous_status: Mapped[str] = mapped_column(String(20), nullable=False)
    new_status: Mapped[str] = mapped_column(String(20), nullable=False)
    customer_reference: Mapped[str | None] = mapped_column(String(100), nullable=True)
    reason: Mapped[str | None] = mapped_column(String(255), nullable=True)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), nullable=False, server_default=func.now()
    )
