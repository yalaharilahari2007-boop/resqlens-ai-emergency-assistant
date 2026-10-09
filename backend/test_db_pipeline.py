from backend.database import Base, SessionLocal, engine
from backend.models.incident import Incident
from backend.models.incident_event import IncidentEvent
from backend.src.intelligence.intelligence_pipeline import process_signal_db


def main():
    # Create all database tables if they do not exist
    Base.metadata.create_all(bind=engine)

    db = SessionLocal()

    try:
        # =====================================================
        # SIGNAL 1 — CREATE NEW INCIDENT
        # =====================================================

        signal_1 = {
            "incident_type": "Fire",
            "location": "Central Market",
            "latitude": 13.6288,
            "longitude": 79.4192,
            "people_affected": 6,
            "severity": "MEDIUM",
            "urgency": "MEDIUM",
            "vulnerability": None,
            "primary_resource": "Fire Rescue",
            "confidence": 0.92,
            "evidence": "Smoke and fire reported",
            "source": "test",
            "timestamp": "2026-10-08T09:10:00",
        }

        result_1 = process_signal_db(
            db,
            signal_1,
        )

        print("\nSIGNAL 1")
        print("--------")
        print("Action:", result_1["action"])
        print("Incident ID:", result_1["incident"].id)
        print("Incident Type:", result_1["incident"].incident_type)
        print("Status:", result_1["incident"].status)
        print("Urgency:", result_1["incident"].urgency)
        print("Severity:", result_1["incident"].severity)
        print("People affected:", result_1["incident"].people_affected)

        # =====================================================
        # SIGNAL 2 — UPDATE SAME INCIDENT
        # =====================================================

        signal_2 = {
            "incident_type": "Fire",
            "location": "Central Market",
            "latitude": 13.6288,
            "longitude": 79.4192,
            "people_affected": 10,
            "severity": "HIGH",
            "urgency": "HIGH",
            "vulnerability": "People trapped",
            "primary_resource": "Fire Rescue",
            "confidence": 0.96,
            "evidence": "Ten people are trapped inside",
            "source": "test",
            "timestamp": "2026-10-08T09:25:00",
        }

        result_2 = process_signal_db(
            db,
            signal_2,
        )

        print("\nSIGNAL 2")
        print("--------")
        print("Action:", result_2["action"])
        print("Incident ID:", result_2["incident"].id)
        print("Incident Type:", result_2["incident"].incident_type)
        print("Status:", result_2["incident"].status)
        print("Urgency:", result_2["incident"].urgency)
        print("Severity:", result_2["incident"].severity)
        print("People affected:", result_2["incident"].people_affected)

        # =====================================================
        # SHOW CHANGES
        # =====================================================

        print("\nCHANGES")
        print("-------")

        changes = result_2.get("changes", [])

        if not changes:
            print("No changes detected.")
        else:
            for change in changes:
                change_type = change.get(
                    "type",
                    "UNKNOWN",
                )

                description = change.get(
                    "description",
                    change_type,
                )

                print(
                    f"{change_type} → {description}"
                )

        # =====================================================
        # SHOW DATABASE INCIDENTS
        # =====================================================

        print("\nDATABASE INCIDENTS")
        print("------------------")

        incidents = (
            db.query(Incident)
            .order_by(Incident.id)
            .all()
        )

        if not incidents:
            print("No incidents found.")
        else:
            for incident in incidents:
                print(
                    f"{incident.id} | "
                    f"{incident.incident_type} | "
                    f"{incident.status} | "
                    f"{incident.urgency} | "
                    f"{incident.severity} | "
                    f"{incident.people_affected}"
                )

        # =====================================================
        # SHOW DATABASE EVENTS
        # =====================================================

        print("\nDATABASE EVENTS")
        print("---------------")

        events = (
            db.query(IncidentEvent)
            .order_by(IncidentEvent.event_time)
            .all()
        )

        if not events:
            print("No events found.")
        else:
            for event in events:
                print(
                    f"{event.event_type} → "
                    f"{event.description}"
                )

                if event.evidence:
                    print(
                        f"Evidence: {event.evidence}"
                    )

    finally:
        db.close()


if __name__ == "__main__":
    main()