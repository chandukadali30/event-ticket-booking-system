from datetime import datetime, timedelta, timezone

from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app.main import app
from app.database import Base, get_db
from app.models import User
from app.services.auth import hash_password, create_access_token


def test_admin_can_create_event():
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
    admin = User(
        name="Admin",
        email="admin@example.com",
        hashed_password=hash_password("SecurePass123"),
        is_admin=True,
    )
    db.add(admin)
    db.commit()
    db.refresh(admin)

    token = create_access_token({"sub": str(admin.id)})
    db.close()

    client = TestClient(app)

    response = client.post(
        "/events/",
        headers={"Authorization": f"Bearer {token}"},
        json={
            "event_code": "EVT001",
            "name": "Music Concert",
            "description": "Live music event",
            "venue": "Hyderabad",
            "category": "Music",
            "event_date": (
                datetime.now(timezone.utc) + timedelta(days=5)
            ).isoformat(),
            "ticket_price": 500,
            "total_seats": 100,
        },
    )

    assert response.status_code == 201
    assert response.json()["event_code"] == "EVT001"
    assert response.json()["available_seats"] == 100

    app.dependency_overrides.clear()
    Base.metadata.drop_all(bind=test_engine)
    test_engine.dispose()
def test_non_admin_cannot_create_event():
    test_engine = create_engine(
        "sqlite://",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )

    TestingSessionLocal = sessionmaker(bind=test_engine)
    Base.metadata.create_all(bind=test_engine)
def test_admin_can_add_seats_to_event():
    test_engine = create_engine(
        "sqlite://",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )

    TestingSessionLocal = sessionmaker(bind=test_engine)
    Base.metadata.create_all(bind=test_engine)

def test_admin_can_add_seats_to_event():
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
    admin = User(
        name="Admin",
        email="addseats@example.com",
        hashed_password=hash_password("SecurePass123"),
        is_admin=True,
    )
    db.add(admin)
    db.commit()
    db.refresh(admin)

    from app.models import Event

    event = Event(
        event_code="SEAT001",
        name="Test Event",
        venue="Hyderabad",
        category="Music",
        event_date=datetime.now(timezone.utc) + timedelta(days=5),
        ticket_price=500,
        total_seats=100,
        available_seats=80,
    )
    db.add(event)
    db.commit()
    db.refresh(event)

    token = create_access_token({"sub": str(admin.id)})
    event_id = event.id
    db.close()

    client = TestClient(app)

    response = client.post(
        f"/api/events/{event_id}/add-seats",
        headers={"Authorization": f"Bearer {token}"},
        json={"seats": 50},
    )

    assert response.status_code == 200
    assert response.json()["total_seats"] == 150
    assert response.json()["available_seats"] == 130

    app.dependency_overrides.clear()
    Base.metadata.drop_all(bind=test_engine)
    test_engine.dispose()

