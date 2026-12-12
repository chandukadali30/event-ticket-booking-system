from app.database import Base, engine
from app import models
from fastapi import FastAPI
from app.routes.auth import router as auth_router
from app.routes.events import router as events_router
from app.routes.bookings import (
    router as bookings_router,
    assessment_router,
)
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="Event Ticket Booking System")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
app.include_router(auth_router)
app.include_router(auth_router, prefix="/api")
app.include_router(events_router)
app.include_router(events_router, prefix="/api")
app.include_router(bookings_router)
app.include_router(assessment_router, prefix="/api")
Base.metadata.create_all(bind=engine)


@app.get("/health")
def health_check():
    return {"status": "ok"}
