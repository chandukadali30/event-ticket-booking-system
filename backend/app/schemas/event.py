from datetime import datetime
from pydantic import BaseModel, Field, ConfigDict


class EventCreate(BaseModel):
    event_code: str = Field(min_length=2, max_length=30)
    name: str = Field(min_length=2, max_length=150)
    description: str | None = None
    venue: str
    category: str
    event_date: datetime
    ticket_price: float = Field(ge=0)
    total_seats: int = Field(ge=1)


class EventUpdate(BaseModel):
    name: str | None = None
    description: str | None = None
    venue: str | None = None
    category: str | None = None
    event_date: datetime | None = None
    ticket_price: float | None = Field(default=None, ge=0)
    total_seats: int | None = Field(default=None, ge=1)


class EventResponse(BaseModel):
    id: int
    event_code: str
    name: str
    description: str | None
    venue: str
    category: str
    event_date: datetime
    ticket_price: float
    total_seats: int
    available_seats: int

    model_config = ConfigDict(from_attributes=True)
class AddSeatsRequest(BaseModel):
    seats: int = Field(ge=1)