from pydantic import BaseModel, Field, ConfigDict
from typing import Optional
from datetime import datetime


class TicketCreate(BaseModel):

    title: str = Field(min_length=3, max_length=150)

    description: str = Field(min_length=5)


class TicketResponse(BaseModel):

    model_config = ConfigDict(from_attributes=True)

    id: int
    title: str
    description: str
    category: Optional[str]
    assigned_team: Optional[str]
    confidence: Optional[float]
    status: str
    created_at: datetime
