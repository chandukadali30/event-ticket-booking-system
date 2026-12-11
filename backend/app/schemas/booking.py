from pydantic import BaseModel, Field, ConfigDict
from datetime import datetime


class BookingCreate(BaseModel):
    event_id: int = Field(gt=0)
    tickets: int = Field(ge=1)


class BookingResponse(BaseModel):
    id: int
    user_id: int
    event_id: int
    tickets: int
    price_at_booking: float
    booking_time: datetime
    status: str

    model_config = ConfigDict(from_attributes=True)