from app.models import Booking


def test_booking_model_has_required_fields():
    columns = Booking.__table__.columns

    required_fields = [
        "user_id",
        "event_id",
        "tickets",
        "price_at_booking",
        "booking_time",
        "status",
    ]

    for field in required_fields:
        assert field in columns


def test_booking_default_status_is_confirmed():
    status_column = Booking.__table__.columns["status"]

    assert status_column.default.arg == "confirmed"
def test_booking_create_schema_rejects_zero_tickets():
    import pytest
    from pydantic import ValidationError
    from app.schemas.booking import BookingCreate

    with pytest.raises(ValidationError):
        BookingCreate(event_id=1, tickets=0)