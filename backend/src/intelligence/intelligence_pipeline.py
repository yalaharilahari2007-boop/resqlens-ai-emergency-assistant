from datetime import datetime

from sqlalchemy.orm import Session

from backend.models.incident import Incident
from backend.models.incident_event import IncidentEvent

from backend.src.intelligence.incident_matcher import match_incident
from backend.src.intelligence.incident_memory import (
    create_incident_memory,
    update_incident_memory,
)
from backend.src.intelligence.change_radar import detect_changes
from backend.src.intelligence.stage_processor import update_stage


# ============================================================
# DATABASE HELPERS
# ============================================================

def _parse_datetime(value):
    """
    Convert ISO timestamp strings into datetime objects.
    """

    if isinstance(value, datetime):
        return value

    if isinstance(value, str):
        return datetime.fromisoformat(
            value.replace("Z", "+00:00")
        )

    return value


def _incident_to_dict(
    incident: Incident,
    description: str = "",
) -> dict:
    """
    Convert database Incident into the dictionary format
    expected by the intelligence modules.
    """

    return {
        "incident_id": str(incident.id),
        "incident_type": incident.incident_type,
        "location": incident.location,
        "latitude": incident.latitude,
        "longitude": incident.longitude,
        "people_affected": incident.people_affected,
        "severity": incident.severity,
        "urgency": incident.urgency,
        "vulnerability": incident.vulnerability,
        "primary_resource": incident.primary_resource,
        "confidence": incident.confidence,
        "status": incident.status,
        "description": description,
        "evidence": description,
        "timestamp": incident.updated_at,
        "last_updated": incident.updated_at,
        "is_new": False,
    }


def _create_event(
    db: Session,
    incident_id: int,
    event_type: str,
    description: str,
    event_time,
    source: str | None = None,
    evidence: str | None = None,
):
    """
    Create and stage an IncidentEvent.
    """

    event = IncidentEvent(
        incident_id=incident_id,
        event_type=event_type,
        description=description,
        event_time=_parse_datetime(event_time),
        source=source,
        evidence=evidence,
    )

    db.add(event)

    return event


# ============================================================
# DATABASE PIPELINE
# ============================================================

def process_signal_db(
    db: Session,
    signal: dict,
):
    """
    Process a signal against incidents stored in the database.

    Flow:

    Signal
       ↓
    Incident Matcher
       ↓
    Create / Update Incident
       ↓
    Incident Memory
       ↓
    Change Radar
       ↓
    Stage Processor
       ↓
    Incident Event
    """

    # --------------------------------------------------------
    # 1. LOAD EXISTING INCIDENTS
    # --------------------------------------------------------

    db_incidents = (
        db.query(Incident)
        .order_by(Incident.updated_at.desc())
        .all()
    )

    existing_incidents = []

    for incident in db_incidents:

        latest_event = (
            db.query(IncidentEvent)
            .filter(
                IncidentEvent.incident_id == incident.id
            )
            .order_by(
                IncidentEvent.event_time.desc()
            )
            .first()
        )

        description = ""

        if latest_event is not None:
            description = (
                latest_event.evidence
                or latest_event.description
                or ""
            )

        existing_incidents.append(
            _incident_to_dict(
                incident,
                description,
            )
        )

    # --------------------------------------------------------
    # 2. NORMALIZE SIGNAL
    # --------------------------------------------------------

    signal = dict(signal)

    signal["timestamp"] = _parse_datetime(
        signal["timestamp"]
    )

    signal.setdefault("latitude", None)
    signal.setdefault("longitude", None)
    signal.setdefault("people_affected", 0)
    signal.setdefault("severity", "MEDIUM")
    signal.setdefault("urgency", "MEDIUM")
    signal.setdefault("vulnerability", None)
    signal.setdefault("primary_resource", None)
    signal.setdefault("confidence", None)
    signal.setdefault("evidence", "")
    signal.setdefault("source", None)

    # --------------------------------------------------------
    # 3. MATCH SIGNAL TO INCIDENT
    # --------------------------------------------------------

    match_result = match_incident(
        signal,
        existing_incidents,
    )

    # ========================================================
    # 4. CREATE NEW INCIDENT
    # ========================================================

    if not match_result["matched"]:

        incident = Incident(
            incident_type=signal.get(
                "incident_type",
                "UNKNOWN",
            ),
            location=signal.get("location"),
            latitude=signal.get("latitude"),
            longitude=signal.get("longitude"),
            urgency=signal.get(
                "urgency",
                "MEDIUM",
            ),
            severity=signal.get(
                "severity",
                "MEDIUM",
            ),
            people_affected=signal.get(
                "people_affected",
                0,
            ),
            vulnerability=signal.get(
                "vulnerability"
            ),
            primary_resource=signal.get(
                "primary_resource"
            ),
            confidence=signal.get(
                "confidence"
            ),
            status="ACTIVE",
        )

        db.add(incident)
        db.flush()

        # Preserve actual signal time.
        incident.created_at = signal["timestamp"]
        incident.updated_at = signal["timestamp"]

        # Create initial event.
        _create_event(
            db=db,
            incident_id=incident.id,
            event_type="INCIDENT_CREATED",
            description=(
                f"New {incident.incident_type} "
                f"incident detected"
            ),
            event_time=signal["timestamp"],
            source=signal.get("source"),
            evidence=signal.get("evidence"),
        )

        incident_dict = _incident_to_dict(
            incident,
            signal.get("evidence", ""),
        )

        incident_dict["incident_id"] = str(
            incident.id
        )

        incident_dict["timestamp"] = signal[
            "timestamp"
        ]

        incident_dict["last_updated"] = signal[
            "timestamp"
        ]

        # Create incident memory.
        incident_dict["memory"] = (
            create_incident_memory(
                incident_dict
            )
        )

        # Determine stage.
        incident_dict = update_stage(
            incident_dict
        )

        db.commit()
        db.refresh(incident)

        return {
            "action": "CREATED",
            "incident": incident,
            "stage": incident_dict.get("stage"),
            "match_score": match_result["score"],
        }

    # ========================================================
    # 5. FIND MATCHED INCIDENT
    # ========================================================

    matched_id = match_result["incident_id"]

    try:
        matched_id = int(matched_id)
    except (TypeError, ValueError):
        pass

    incident = (
        db.query(Incident)
        .filter(
            Incident.id == matched_id
        )
        .first()
    )

    if incident is None:

        db.rollback()

        return {
            "action": "ERROR",
            "message": (
                "Matched incident was not found "
                "in database"
            ),
        }

    # --------------------------------------------------------
    # 6. SAVE OLD STATE
    # --------------------------------------------------------

    old_state = {
        "people_affected": incident.people_affected,
        "severity": incident.severity,
        "urgency": incident.urgency,
        "vulnerability": incident.vulnerability,
        "status": incident.status,
    }

    # --------------------------------------------------------
    # 7. UPDATE INCIDENT
    # --------------------------------------------------------

    fields_to_update = [
        "incident_type",
        "location",
        "latitude",
        "longitude",
        "people_affected",
        "severity",
        "urgency",
        "vulnerability",
        "primary_resource",
        "confidence",
    ]

    for field in fields_to_update:

        if (
            field in signal
            and signal[field] is not None
        ):
            setattr(
                incident,
                field,
                signal[field],
            )

    # IMPORTANT:
    # The latest signal becomes the incident's
    # latest update time.
    incident.updated_at = signal["timestamp"]

    # --------------------------------------------------------
    # 8. STATUS UPDATE
    # --------------------------------------------------------

    if signal.get("status") in [
        "ACTIVE",
        "RESCUE IN PROGRESS",
        "RESOLVED",
    ]:
        incident.status = signal["status"]

    # --------------------------------------------------------
    # 9. NEW STATE
    # --------------------------------------------------------

    new_state = {
        "people_affected": incident.people_affected,
        "severity": incident.severity,
        "urgency": incident.urgency,
        "vulnerability": incident.vulnerability,
        "status": incident.status,
    }

    # --------------------------------------------------------
    # 10. CHANGE RADAR
    # --------------------------------------------------------

    changes = detect_changes(
        old_state,
        new_state,
    )

    # --------------------------------------------------------
    # 11. RESCUE STATUS
    # --------------------------------------------------------

    if any(
        change.get("type") == "RESCUE_STARTED"
        for change in changes
    ):
        incident.status = "RESCUE IN PROGRESS"

    # --------------------------------------------------------
    # 12. INCIDENT MEMORY
    # --------------------------------------------------------

    incident_dict = _incident_to_dict(
        incident,
        signal.get("evidence", ""),
    )

    incident_dict["incident_id"] = str(
        incident.id
    )

    incident_dict["timestamp"] = signal[
        "timestamp"
    ]

    incident_dict["last_updated"] = signal[
        "timestamp"
    ]

    incident_dict["memory"] = (
        create_incident_memory(
            incident_dict
        )
    )

    incident_dict["memory"] = (
        update_incident_memory(
            incident_dict["memory"],
            signal,
        )
    )

    # --------------------------------------------------------
    # 13. STAGE PROCESSOR
    # --------------------------------------------------------

    incident_dict = update_stage(
        incident_dict
    )

    # --------------------------------------------------------
    # 14. STORE CHANGE EVENTS
    # --------------------------------------------------------

    for change in changes:

        change_type = change.get(
            "type",
            "INCIDENT_CHANGED",
        )

        description = change.get(
            "description",
            change_type,
        )

        _create_event(
            db=db,
            incident_id=incident.id,
            event_type=change_type,
            description=description,
            event_time=signal["timestamp"],
            source=signal.get("source"),
            evidence=signal.get("evidence"),
        )

    # --------------------------------------------------------
    # 15. GENERAL SIGNAL UPDATE EVENT
    # --------------------------------------------------------

    if not changes:

        _create_event(
            db=db,
            incident_id=incident.id,
            event_type="SIGNAL_UPDATE",
            description=(
                "New signal received for "
                "existing incident"
            ),
            event_time=signal["timestamp"],
            source=signal.get("source"),
            evidence=signal.get("evidence"),
        )

    # --------------------------------------------------------
    # 16. SAVE
    # --------------------------------------------------------

    db.commit()
    db.refresh(incident)

    # --------------------------------------------------------
    # 17. RETURN
    # --------------------------------------------------------

    return {
        "action": "UPDATED",
        "incident": incident,
        "stage": incident_dict.get("stage"),
        "changes": changes,
        "match_score": match_result["score"],
    }


# ============================================================
# ORIGINAL IN-MEMORY PIPELINE
# ============================================================

def process_signal(
    signal,
    existing_incidents,
):
    """
    Original Member 3 in-memory pipeline.

    Kept so existing tests continue to work.
    """

    match_result = match_incident(
        signal,
        existing_incidents,
    )

    # --------------------------------------------------------
    # CREATE
    # --------------------------------------------------------

    if not match_result["matched"]:

        incident = {
            "incident_id": signal["incident_id"],
            "incident_type": signal.get(
                "incident_type"
            ),
            "location": signal.get(
                "location"
            ),
            "latitude": signal.get(
                "latitude"
            ),
            "longitude": signal.get(
                "longitude"
            ),
            "people_affected": signal.get(
                "people_affected",
                0,
            ),
            "severity": signal.get(
                "severity",
                "LOW",
            ),
            "urgency": signal.get(
                "urgency",
                "LOW",
            ),
            "vulnerability": signal.get(
                "vulnerability"
            ),
            "primary_resource": signal.get(
                "primary_resource"
            ),
            "status": "ACTIVE",
            "description": signal.get(
                "evidence",
                "",
            ),
            "evidence": signal.get(
                "evidence",
                "",
            ),
            "timestamp": signal["timestamp"],
            "last_updated": signal["timestamp"],
            "is_new": True,
        }

        incident["memory"] = (
            create_incident_memory(
                incident
            )
        )

        incident = update_stage(
            incident
        )

        existing_incidents.append(
            incident
        )

        return {
            "action": "CREATED",
            "incident": incident,
            "match_score": match_result[
                "score"
            ],
        }

    # --------------------------------------------------------
    # UPDATE
    # --------------------------------------------------------

    incident_id = match_result[
        "incident_id"
    ]

    incident = next(
        incident
        for incident in existing_incidents
        if incident["incident_id"]
        == incident_id
    )

    old_state = {
        "people_affected": incident.get(
            "people_affected",
            0,
        ),
        "severity": incident.get(
            "severity"
        ),
        "urgency": incident.get(
            "urgency"
        ),
        "vulnerability": incident.get(
            "vulnerability"
        ),
        "status": incident.get(
            "status"
        ),
    }

    incident["memory"] = (
        update_incident_memory(
            incident.get(
                "memory",
                {},
            ),
            signal,
        )
    )

    for field in [
        "people_affected",
        "severity",
        "urgency",
        "vulnerability",
        "primary_resource",
    ]:

        if field in signal:
            incident[field] = signal[field]

    incident["evidence"] = signal.get(
        "evidence",
        incident.get(
            "evidence",
            "",
        ),
    )

    incident["timestamp"] = signal[
        "timestamp"
    ]

    incident["last_updated"] = signal[
        "timestamp"
    ]

    new_state = {
        "people_affected": incident.get(
            "people_affected",
            0,
        ),
        "severity": incident.get(
            "severity"
        ),
        "urgency": incident.get(
            "urgency"
        ),
        "vulnerability": incident.get(
            "vulnerability"
        ),
        "status": incident.get(
            "status"
        ),
    }

    changes = detect_changes(
        old_state,
        new_state,
    )

    if any(
        change.get("type")
        == "RESCUE_STARTED"
        for change in changes
    ):
        incident["status"] = (
            "RESCUE IN PROGRESS"
        )

    incident = update_stage(
        incident
    )

    return {
        "action": "UPDATED",
        "incident": incident,
        "changes": changes,
        "match_score": match_result[
            "score"
        ],
    }