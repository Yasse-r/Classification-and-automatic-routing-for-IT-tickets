
from sqlalchemy import (
    Column, Integer, String, Text,
    Float, DateTime, func
)

from app.database import Base


class Ticket(Base):

    __tablename__ = "tickets"

    id = Column(Integer, primary_key=True, index=True)

    title = Column(String(150), nullable=False)

    description = Column(Text, nullable=False)

    category = Column(String(50), nullable=True)

    assigned_team = Column(String(100), nullable=True)

    confidence = Column(Float, nullable=True)

    status = Column(
        String(50),
        nullable=False,
        default="En attente de classification"
    )

    created_at = Column(
        DateTime,
        server_default=func.now()
    )
