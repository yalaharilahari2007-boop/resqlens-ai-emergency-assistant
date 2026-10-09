from backend.database import Base, SessionLocal, engine
from backend.models.incident import Incident
from backend.models.incident_event import IncidentEvent
from backend.src.intelligence.intelligence_pipeline import process_signal_db


# Make sure tables exist
Base.metadata.create_all(bind=engine)


TEST_LOCATION = "TEST Central Market"


def main():
    db = SessionLocal()

    try:
        # -------------------------------------------------
        # CLEAN ONLY OUR TEST DATA
        # -------------------------------------------------

        old_incidents = (
            db.query(Incident)
            .filter(
                Incident.location == TEST_LOCATION
            )
            .all()
        )

        for incident in old_incidents:
            db.query(IncidentEvent).filter(
                IncidentEvent.incident_id == incident.id
            ).delete(
                synchronize_session=False
            )

            db.delete(incident)

        db.commit()

        # -------------------------------------------------
        # SIGNAL 1 — CREATE INCIDENT
        # -------------------------------------------------

        signal_1 = {
            "incident_type": "Fire",
            "location": TEST_LOCATION,
            "latitude": 12.9716,
            "longitude": 77.5946,
            "people_affected": 6,
            "severity": "MEDIUM",
            "urgency": "MEDIUM",
            "vulnerability": None,
            "primary_resource": "Fire Rescue",
            "confidence": 0.92,
            "evidence": "Fire reported near TEST Central Market",
            "timestamp": "2026-10-09T09:10:00",
            "source": "TEST",
        }

        result_1 = process_signal_db(
            db,
            signal_1,
        )

        incident_id = result_1["incident"].id

        print("\nSIGNAL 1")
        print("--------")
        print("Action:", result_1["action"])
        print("Incident ID:", incident_id)
        print("Status:", result_1["incident"].status)

        # -------------------------------------------------
        # SIGNAL 2 — UPDATE SAME INCIDENT
        # -------------------------------------------------

        signal_2 = {
            "incident_type": "Fire",
            "location": TEST_LOCATION,
            "latitude": 12.9716,
            "longitude": 77.5946,
            "people_affected": 10,
            "severity": "HIGH",
            "urgency": "HIGH",
            "vulnerability": "People trapped",
            "primary_resource": "Fire Rescue",
            "confidence": 0.96,
            "evidence": "Ten people are trapped inside",
            "timestamp": "2026-10-09T09:25:00",
            "source": "TEST",
        }

        result_2 = process_signal_db(
            db,
            signal_2,
        )

        print("\nSIGNAL 2")
        print("--------")
        print("Action:", result_2["action"])
        print("Incident ID:", result_2["incident"].id)
        print("Status:", result_2["incident"].status)
        print("Severity:", result_2["incident"].severity)
        print("Urgency:", result_2["incident"].urgency)
        print(
            "People affected:",
            result_2["incident"].people_affected,
        )

        print("\nCHANGES")
        print("-------")

        for change in result_2.get("changes", []):
            print(
                change["type"],
                "→",
                change["description"],
            )

        # -------------------------------------------------
        # CHECK DATABASE EVENTS
        # -------------------------------------------------

        events = (
            db.query(IncidentEvent)
            .filter(
                IncidentEvent.incident_id == incident_id
            )
            .order_by(
                IncidentEvent.event_time.asc()
            )
            .all()
        )

        print("\nDATABASE EVENTS")
        print("---------------")

        for event in events:
            print(
                event.event_type,
                "→",
                event.description,
            )

    finally:
        db.close()


if __name__ == "__main__":
    main()