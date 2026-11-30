from datetime import datetime, timezone

from sqlalchemy import (
    Column,
    Integer,
    String,
    Text,
    DateTime
)

from app.database import Base


class Quotation(Base):

    __tablename__ = "quotations"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    customer_name = Column(String(150), nullable=False)

    service_type = Column(String(100), nullable=False)

    description = Column(Text, default="")

    material_cost = Column(Integer, nullable=False)

    labour_cost = Column(Integer, nullable=False)

    markup_percentage = Column(String(30), nullable=False)

    total_cost = Column(Integer, nullable=False)

    profit_amount = Column(Integer, nullable=False)

    final_amount = Column(Integer, nullable=False)

    created_at = Column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        nullable=False
    )