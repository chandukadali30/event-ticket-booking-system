from datetime import datetime, timedelta, timezone


def test_event_model_has_required_fields():
    from app.models import Event

    columns = Event.__table__.columns

    required_fields = [
        "event_code",
        "name",
        "venue",
        "category",
        "event_date",
        "ticket_price",
        "total_seats",
        "available_seats",
    ]

    for field in required_fields:
        assert field in columns


def test_event_code_is_unique():
    from app.models import Event

    assert Event.__table__.columns["event_code"].unique is True
def test_event_create_schema_rejects_zero_seats():
    import pytest
    from pydantic import ValidationError
    from app.schemas.event import EventCreate

    with pytest.raises(ValidationError):
        EventCreate(
            event_code="EVT001",
            name="Music Concert",
            venue="Hyderabad",
            category="Music",
            event_date=datetime.now(timezone.utc) + timedelta(days=5),
            ticket_price=500,
            total_seats=0,
        )