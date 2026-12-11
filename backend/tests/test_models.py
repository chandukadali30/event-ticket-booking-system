from app.database import Base
from app.models import User, Event, Booking


def test_all_database_models_are_registered():
    tables = Base.metadata.tables

    assert "users" in tables
    assert "events" in tables
    assert "bookings" in tables


def test_user_email_is_unique():
    email_column = User.__table__.columns["email"]

    assert email_column.unique is True


def test_event_code_is_unique():
    event_code_column = Event.__table__.columns["event_code"]

    assert event_code_column.unique is True


def test_booking_has_required_fields():
    columns = Booking.__table__.columns

    assert "user_id" in columns
    assert "event_id" in columns
    assert "tickets" in columns
    assert "price_at_booking" in columns
    assert "status" in columns