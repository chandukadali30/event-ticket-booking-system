from datetime import datetime, timedelta, timezone

from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app.main import app
from app.database import Base, get_db
from app.models import User, Event
from app.services.auth import hash_password, create_access_token


def test_user_can_book_tickets():
    test_engine = create_engine(
        "sqlite://",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )

    TestingSessionLocal = sessionmaker(bind=test_engine)
    Base.metadata.create_all(bind=test_engine)

    def override_get_db():
        db = TestingSessionLocal()
        try:
            yield db
        finally:
            db.close()

    app.dependency_overrides[get_db] = override_get_db

    db = TestingSessionLocal()

    user = User(
        name="Test User",
        email="booking@example.com",
        hashed_password=hash_password("SecurePass123"),
    )

    event = Event(
        event_code="BOOK001",
        name="Music Concert",
        venue="Hyderabad",
        category="Music",
        event_date=datetime.now(timezone.utc) + timedelta(days=5),
        ticket_price=500,
        total_seats=100,
        available_seats=100,
    )

    db.add_all([user, event])
    db.commit()
    db.refresh(user)
    db.refresh(event)

    token = create_access_token({"sub": str(user.id)})
    event_id = event.id
    db.close()

    client = TestClient(app)

    response = client.post(
        "/bookings/",
        headers={"Authorization": f"Bearer {token}"},
        json={"event_id": event_id, "tickets": 2},
    )

    assert response.status_code == 201
    assert response.json()["tickets"] == 2
    assert response.json()["price_at_booking"] == 500

    db = TestingSessionLocal()
    updated_event = db.query(Event).filter(Event.id == event_id).first()
    assert updated_event.available_seats == 98
    db.close()

    app.dependency_overrides.clear()
    Base.metadata.drop_all(bind=test_engine)
    test_engine.dispose()
def test_user_cannot_book_more_than_available_seats():
    test_engine = create_engine(
        "sqlite://",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )

    TestingSessionLocal = sessionmaker(bind=test_engine)
    Base.metadata.create_all(bind=test_engine)

    def override_get_db():
        db = TestingSessionLocal()
        try:
            yield db
        finally:
            db.close()

    app.dependency_overrides[get_db] = override_get_db

    db = TestingSessionLocal()

    user = User(
        name="Test User",
        email="limited@example.com",
        hashed_password=hash_password("SecurePass123"),
    )

    event = Event(
        event_code="LIMIT001",
        name="Limited Concert",
        venue="Hyderabad",
        category="Music",
        event_date=datetime.now(timezone.utc) + timedelta(days=5),
        ticket_price=500,
        total_seats=2,
        available_seats=2,
    )

    db.add_all([user, event])
    db.commit()
    db.refresh(user)
    db.refresh(event)

    token = create_access_token({"sub": str(user.id)})
    event_id = event.id
    db.close()

    client = TestClient(app)

    response = client.post(
        "/bookings/",
        headers={"Authorization": f"Bearer {token}"},
        json={"event_id": event_id, "tickets": 3},
    )

    assert response.status_code == 400

    app.dependency_overrides.clear()
    Base.metadata.drop_all(bind=test_engine)
    test_engine.dispose()
def test_user_can_view_own_bookings():
    test_engine = create_engine(
        "sqlite://",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )

    TestingSessionLocal = sessionmaker(bind=test_engine)
    Base.metadata.create_all(bind=test_engine)

    def override_get_db():
        db = TestingSessionLocal()
        try:
            yield db
        finally:
            db.close()

    app.dependency_overrides[get_db] = override_get_db

    db = TestingSessionLocal()

    user = User(
        name="Test User",
        email="mybooking@example.com",
        hashed_password=hash_password("SecurePass123"),
    )

    event = Event(
        event_code="MYBOOK001",
        name="My Concert",
        venue="Hyderabad",
        category="Music",
        event_date=datetime.now(timezone.utc) + timedelta(days=5),
        ticket_price=500,
        total_seats=10,
        available_seats=10,
    )

    db.add_all([user, event])
    db.commit()
    db.refresh(user)
    db.refresh(event)

    token = create_access_token({"sub": str(user.id)})
    event_id = event.id
    db.close()

    client = TestClient(app)

    client.post(
        "/bookings/",
        headers={"Authorization": f"Bearer {token}"},
        json={"event_id": event_id, "tickets": 2},
    )

    response = client.get(
        "/bookings/my",
        headers={"Authorization": f"Bearer {token}"},
    )

    assert response.status_code == 200
    assert len(response.json()) == 1
    assert response.json()[0]["tickets"] == 2

    app.dependency_overrides.clear()
    Base.metadata.drop_all(bind=test_engine)
    test_engine.dispose()
def test_user_can_cancel_booking_and_restore_seats():
    test_engine = create_engine(
        "sqlite://",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )

    TestingSessionLocal = sessionmaker(bind=test_engine)
    Base.metadata.create_all(bind=test_engine)

    def override_get_db():
        db = TestingSessionLocal()
        try:
            yield db
        finally:
            db.close()

    app.dependency_overrides[get_db] = override_get_db

    db = TestingSessionLocal()

    user = User(
        name="Test User",
        email="cancel@example.com",
        hashed_password=hash_password("SecurePass123"),
    )

    event = Event(
        event_code="CANCEL001",
        name="Cancel Test Event",
        venue="Hyderabad",
        category="Music",
        event_date=datetime.now(timezone.utc) + timedelta(days=5),
        ticket_price=500,
        total_seats=10,
        available_seats=10,
    )

    db.add_all([user, event])
    db.commit()
    db.refresh(user)
    db.refresh(event)

    token = create_access_token({"sub": str(user.id)})
    event_id = event.id
    db.close()

    client = TestClient(app)
    headers = {"Authorization": f"Bearer {token}"}

    booking_response = client.post(
        "/bookings/",
        headers=headers,
        json={"event_id": event_id, "tickets": 2},
    )

    booking_id = booking_response.json()["id"]

    cancel_response = client.delete(
        f"/bookings/{booking_id}",
        headers=headers,
    )

    assert cancel_response.status_code == 200

    db = TestingSessionLocal()
    updated_event = db.query(Event).filter(Event.id == event_id).first()

    assert updated_event.available_seats == 10

    db.close()
    app.dependency_overrides.clear()
    Base.metadata.drop_all(bind=test_engine)
    test_engine.dispose()
def test_user_cannot_cancel_booking_twice():
    test_engine = create_engine(
        "sqlite://",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )

    TestingSessionLocal = sessionmaker(bind=test_engine)
    Base.metadata.create_all(bind=test_engine)

    def override_get_db():
        db = TestingSessionLocal()
        try:
            yield db
        finally:
            db.close()

    app.dependency_overrides[get_db] = override_get_db

    db = TestingSessionLocal()

    user = User(
        name="Test User",
        email="doublecancel@example.com",
        hashed_password=hash_password("SecurePass123"),
    )

    event = Event(
        event_code="DOUBLE001",
        name="Double Cancel Test",
        venue="Hyderabad",
        category="Music",
        event_date=datetime.now(timezone.utc) + timedelta(days=5),
        ticket_price=500,
        total_seats=10,
        available_seats=10,
    )

    db.add_all([user, event])
    db.commit()
    db.refresh(user)
    db.refresh(event)

    token = create_access_token({"sub": str(user.id)})
    event_id = event.id
    db.close()

    client = TestClient(app)
    headers = {"Authorization": f"Bearer {token}"}

    booking_response = client.post(
        "/bookings/",
        headers=headers,
        json={"event_id": event_id, "tickets": 2},
    )

    booking_id = booking_response.json()["id"]

    client.delete(f"/bookings/{booking_id}", headers=headers)

    second_response = client.delete(
        f"/bookings/{booking_id}",
        headers=headers,
    )

    assert second_response.status_code == 400
    assert second_response.json()["detail"] == "Booking already cancelled"

    app.dependency_overrides.clear()
    Base.metadata.drop_all(bind=test_engine)
    test_engine.dispose()
    
def test_user_can_book_tickets_using_assessment_endpoint():
    test_engine = create_engine(
        "sqlite://",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
    TestingSessionLocal = sessionmaker(bind=test_engine)
    Base.metadata.create_all(bind=test_engine)

    def override_get_db():
        db = TestingSessionLocal()
        try:
            yield db
        finally:
            db.close()

    app.dependency_overrides[get_db] = override_get_db

    db = TestingSessionLocal()
    user = User(
        name="Test User",
        email="assessment@example.com",
        hashed_password=hash_password("SecurePass123"),
    )
    event = Event(
        event_code="ASSESS001",
        name="Assessment Test",
        venue="Hyderabad",
        category="Music",
        event_date=datetime.now(timezone.utc) + timedelta(days=5),
        ticket_price=500,
        total_seats=10,
        available_seats=10,
    )

    db.add_all([user, event])
    db.commit()
    db.refresh(user)
    db.refresh(event)

    token = create_access_token({"sub": str(user.id)})
    event_id = event.id
    db.close()

    client = TestClient(app)
    response = client.post(
        f"/api/events/{event_id}/book",
        headers={"Authorization": f"Bearer {token}"},
        json={"tickets": 2},
    )

    assert response.status_code == 201
    assert response.json()["tickets"] == 2

    app.dependency_overrides.clear()
    Base.metadata.drop_all(bind=test_engine)
    test_engine.dispose()