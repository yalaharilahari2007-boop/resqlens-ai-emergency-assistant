from datetime import datetime

from incident_matcher import match_incident


existing_incidents = [
    {
        "incident_id": "INC-1001",
        "incident_type": "Fire",
        "latitude": 12.9716,
        "longitude": 77.5946,
        "last_updated": datetime.fromisoformat(
            "2026-10-08T09:05:00"
        ),
        "description": "Fire near Central Market"
    }
]


new_signal = {
    "incident_type": "Fire",
    "latitude": 12.9718,
    "longitude": 77.5948,
    "timestamp": datetime.fromisoformat(
        "2026-10-08T09:12:00"
    ),
    "evidence": "Smoke and fire reported near Central Market"
}


result = match_incident(
    new_signal,
    existing_incidents
)


print("\nMATCHING RESULT")
print("----------------")
print("Matched:", result["matched"])
print("Incident ID:", result["incident_id"])
print("Score:", result["score"])