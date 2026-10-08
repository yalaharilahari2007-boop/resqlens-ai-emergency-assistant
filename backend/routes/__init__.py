from backend.routes.signal_routes import router as signal_router
from backend.routes.incident_routes import router as incident_router
from backend.routes.responder_routes import router as responder_router

__all__ = [
    "signal_router",
    "incident_router",
    "responder_router",
]