from fastapi import FastAPI

from backend.database import Base, engine
from backend.models import (
    Signal,
    Incident,
    IncidentEvent,
    HourlyMetric,
)

from backend.routes.signal_routes import router as signal_router
from backend.routes.incident_routes import router as incident_router
from backend.routes.responder_routes import router as responder_router


Base.metadata.create_all(bind=engine)


app = FastAPI(
    title="RESQLENS Emergency Assistant API",
)


app.include_router(signal_router)
app.include_router(incident_router)
app.include_router(responder_router)


@app.get("/")
def root():
    return {
        "message": "RESQLENS Backend is running"
    }