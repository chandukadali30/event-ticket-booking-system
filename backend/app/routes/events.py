from datetime import datetime, timezone

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Event
from app.schemas.event import EventCreate, EventUpdate, EventResponse, AddSeatsRequest
from app.services.dependencies import get_current_admin

router = APIRouter(prefix="/events", tags=["Events"])

@router.post("", response_model=EventResponse, status_code=201)
@router.post("/", response_model=EventResponse, status_code=201)
def create_event(
    event_data: EventCreate,
    db: Session = Depends(get_db),
    admin=Depends(get_current_admin),
):
    existing = db.query(Event).filter(
        Event.event_code == event_data.event_code
    ).first()

    if existing:
        raise HTTPException(status_code=400, detail="Event code already exists")

    if event_data.event_date <= datetime.now(timezone.utc):
        raise HTTPException(status_code=400, detail="Event date must be in the future")

    new_event = Event(
        **event_data.model_dump(),
        available_seats=event_data.total_seats,
    )

    db.add(new_event)
    db.commit()
    db.refresh(new_event)

    return new_event

@router.get("/search", response_model=list[EventResponse])
@router.get("", response_model=list[EventResponse])
@router.get("/", response_model=list[EventResponse])
def list_events(
    name: str | None = None,
    venue: str | None = None,
    category: str | None = None,
    event_date: datetime | None = None,
    min_price: float | None = Query(default=None, ge=0),
    max_price: float | None = Query(default=None, ge=0),
    db: Session = Depends(get_db),
):
    query = db.query(Event).filter(
        Event.event_date > datetime.now(timezone.utc)
    )

    if name:
        query = query.filter(Event.name.ilike(f"%{name}%"))
    if venue:
        query = query.filter(Event.venue.ilike(f"%{venue}%"))
    if category:
        query = query.filter(Event.category.ilike(f"%{category}%"))
    if event_date:
        query = query.filter(Event.event_date >= event_date)
    if min_price is not None:
        query = query.filter(Event.ticket_price >= min_price)
    if max_price is not None:
        query = query.filter(Event.ticket_price <= max_price)

    return query.order_by(Event.event_date).all()


@router.put("/{event_id}", response_model=EventResponse)
def update_event(
    event_id: int,
    event_data: EventUpdate,
    db: Session = Depends(get_db),
    admin=Depends(get_current_admin),
):
    event = db.query(Event).filter(Event.id == event_id).first()

    if not event:
        raise HTTPException(status_code=404, detail="Event not found")

    updates = event_data.model_dump(exclude_unset=True)

    if "event_date" in updates and updates["event_date"] <= datetime.now(timezone.utc):
        raise HTTPException(status_code=400, detail="Event date must be in the future")

    if "total_seats" in updates:
        booked_seats = event.total_seats - event.available_seats

        if updates["total_seats"] < booked_seats:
            raise HTTPException(
                status_code=400,
                detail="Total seats cannot be less than already booked seats",
            )

        event.available_seats = updates["total_seats"] - booked_seats

    for key, value in updates.items():
        setattr(event, key, value)

    db.commit()
    db.refresh(event)

    return event


@router.delete("/{event_id}", status_code=204)
def delete_event(
    event_id: int,
    db: Session = Depends(get_db),
    admin=Depends(get_current_admin),
):
    event = db.query(Event).filter(Event.id == event_id).first()

    if not event:
        raise HTTPException(status_code=404, detail="Event not found")

    db.delete(event)
    db.commit()
@router.post("/{event_id}/add-seats", response_model=EventResponse)
def add_event_seats(
    event_id: int,
    seats_data: AddSeatsRequest,
    db: Session = Depends(get_db),
    admin=Depends(get_current_admin),
):
    event = db.query(Event).filter(Event.id == event_id).first()

    if not event:
        raise HTTPException(status_code=404, detail="Event not found")

    event.total_seats += seats_data.seats
    event.available_seats += seats_data.seats

    db.commit()
    db.refresh(event)

    return event