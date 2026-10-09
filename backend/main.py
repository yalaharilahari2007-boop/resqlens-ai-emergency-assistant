
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from backend.database import Base, engine

# Import models so SQLAlchemy registers all tables
from backend.models import (
    Signal,
    Incident,
    IncidentEvent,
    HourlyMetric,
)

# Import routers
from backend.routes.signal_routes import router as signal_router
from backend.routes.incident_routes import router as incident_router
from backend.routes.incident_event_routes import (
    router as incident_event_router,
)
from backend.routes.responder_routes import router as responder_router


# Create database tables
Base.metadata.create_all(bind=engine)


# Create FastAPI application
app = FastAPI(
    title="RESQLENS Emergency Assistant API",
    description="Backend API for the RESQLENS AI Emergency Assistant",
    version="1.0.0",
)


# Configure CORS for the frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://localhost:5174",
        "http://localhost:5175",
        "http://127.0.0.1:5173",
        "http://127.0.0.1:5174",
        "http://127.0.0.1:5175",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Register API routers
app.include_router(signal_router)
app.include_router(incident_router)
app.include_router(incident_event_router)
app.include_router(responder_router)


@app.get("/")
def root():
    return {
        "message": "RESQLENS Backend is running"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "service": "RESQLENS Backend",
    }
