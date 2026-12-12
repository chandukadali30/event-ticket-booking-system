from datetime import datetime, timezone

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Booking, Event
from app.schemas.booking import BookingCreate, BookingResponse
from app.services.dependencies import get_current_user
from pydantic import BaseModel, Field

router = APIRouter(prefix="/bookings", tags=["Bookings"])
assessment_router = APIRouter(tags=["Assessment Bookings"])


class EventBookingCreate(BaseModel):
    tickets: int = Field(ge=1)


@assessment_router.post(
    "/events/{event_id}/book",
    response_model=BookingResponse,
    status_code=201,
)
def book_event_tickets(
    event_id: int,
    booking_data: EventBookingCreate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    return book_tickets(
        BookingCreate(
            event_id=event_id,
            tickets=booking_data.tickets,
        ),
        db,
        current_user,
    )


@router.post("/", response_model=BookingResponse, status_code=201)
def book_tickets(
    booking_data: BookingCreate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    event = db.query(Event).filter(
        Event.id == booking_data.event_id
    ).first()

    if not event:
        raise HTTPException(status_code=404, detail="Event not found")

    event_date = event.event_date
    if event_date.tzinfo is None:
        event_date = event_date.replace(tzinfo=timezone.utc)

    if event_date <= datetime.now(timezone.utc):
        raise HTTPException(status_code=400, detail="Event has already started")

    if booking_data.tickets > event.available_seats:
        raise HTTPException(status_code=400, detail="Not enough tickets available")

    booking = Booking(
        user_id=current_user.id,
        event_id=event.id,
        tickets=booking_data.tickets,
        price_at_booking=event.ticket_price,
    )

    event.available_seats -= booking_data.tickets

    db.add(booking)
    db.commit()
    db.refresh(booking)

    return booking

@assessment_router.get("/bookings/me", response_model=list[BookingResponse])
@router.get("/my", response_model=list[BookingResponse])
def my_bookings(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    return db.query(Booking).filter(
        Booking.user_id == current_user.id
    ).order_by(Booking.booking_time.desc()).all()

@assessment_router.post("/bookings/{booking_id}/cancel")
@router.delete("/{booking_id}")
def cancel_booking(
    booking_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    booking = db.query(Booking).filter(
        Booking.id == booking_id,
        Booking.user_id == current_user.id,
    ).first()

    if not booking:
        raise HTTPException(status_code=404, detail="Booking not found")

    if booking.status == "cancelled":
        raise HTTPException(status_code=400, detail="Booking already cancelled")

    event = db.query(Event).filter(
        Event.id == booking.event_id
    ).first()

    if not event:
        raise HTTPException(status_code=404, detail="Event not found")

    event_date = event.event_date
    if event_date.tzinfo is None:
        event_date = event_date.replace(tzinfo=timezone.utc)

    if event_date <= datetime.now(timezone.utc):
        raise HTTPException(
            status_code=400,
            detail="Cannot cancel after the event has started",
        )

    booking.status = "cancelled"
    event.available_seats += booking.tickets

    db.commit()

    return {"message": "Booking cancelled successfully"}