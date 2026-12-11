from sqlalchemy import Column, Integer, Float, DateTime, String, ForeignKey
from app.database import Base
from datetime import datetime


class Booking(Base):
    __tablename__ = "bookings"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    event_id = Column(Integer, ForeignKey("events.id"), nullable=False)
    tickets = Column(Integer, nullable=False)
    price_at_booking = Column(Float, nullable=False)
    booking_time = Column(DateTime, default=datetime.utcnow, nullable=False)
    status = Column(String, default="confirmed", nullable=False)