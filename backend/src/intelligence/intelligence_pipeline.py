from incident_matcher import match_incident
from incident_memory import (
    create_incident_memory,
    update_incident_memory
)
from change_radar import detect_changes
from stage_processor import update_stage


def process_signal(signal, existing_incidents):
    """
    Process one Incident DNA signal through
    the complete Member 3 intelligence pipeline.
    """

    # -------------------------------------------------
    # 1. FIND EXISTING INCIDENT
    # -------------------------------------------------

    match_result = match_incident(
        signal,
        existing_incidents
    )

    # -------------------------------------------------
    # 2. NEW INCIDENT
    # -------------------------------------------------

    if not match_result["matched"]:

        incident = {
            "incident_id": signal["incident_id"],
            "incident_type": signal.get("incident_type"),
            "location": signal.get("location"),
            "latitude": signal["latitude"],
            "longitude": signal["longitude"],
            "people_affected": signal.get(
                "people_affected",
                0
            ),
            "severity": signal.get(
                "severity",
                "LOW"
            ),
            "urgency": signal.get(
                "urgency",
                "LOW"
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
                ""
            ),
            "evidence": signal.get(
                "evidence",
                ""
            ),
            "timestamp": signal["timestamp"],
            "last_updated": signal["timestamp"],
            "is_new": True
        }

        # Create initial memory
        incident["memory"] = create_incident_memory(
            incident
        )

        # Determine stage
        incident = update_stage(incident)

        # Add to existing incidents
        existing_incidents.append(incident)

        return {
            "action": "CREATED",
            "incident": incident,
            "match_score": match_result["score"]
        }

    # -------------------------------------------------
    # 3. EXISTING INCIDENT
    # -------------------------------------------------

    incident_id = match_result["incident_id"]

    incident = next(
        incident
        for incident in existing_incidents
        if incident["incident_id"] == incident_id
    )

    # -------------------------------------------------
    # 4. SAVE PREVIOUS STATE
    # -------------------------------------------------

    old_state = {
        "people_affected": incident.get(
            "people_affected",
            0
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
        )
    }

    # -------------------------------------------------
    # 5. UPDATE INCIDENT MEMORY
    # -------------------------------------------------

    incident["memory"] = update_incident_memory(
        incident["memory"],
        signal
    )

    # -------------------------------------------------
    # 6. UPDATE INCIDENT FIELDS
    # -------------------------------------------------

    for field in [
        "people_affected",
        "severity",
        "urgency",
        "vulnerability",
        "primary_resource"
    ]:

        if field in signal:
            incident[field] = signal[field]

    incident["evidence"] = signal.get(
        "evidence",
        incident.get("evidence", "")
    )

    incident["timestamp"] = signal["timestamp"]

    # IMPORTANT:
    # Update the time of the latest signal
    incident["last_updated"] = signal["timestamp"]

    # -------------------------------------------------
    # 7. CHANGE RADAR
    # -------------------------------------------------

    new_state = {
        "people_affected": incident.get(
            "people_affected",
            0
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
        )
    }

    changes = detect_changes(
        old_state,
        new_state
    )

    # -------------------------------------------------
    # 8. UPDATE STATUS
    # -------------------------------------------------

    if any(
        change["type"] == "RESCUE_STARTED"
        for change in changes
    ):
        incident["status"] = "RESCUE IN PROGRESS"

    # -------------------------------------------------
    # 9. DETERMINE STAGE
    # -------------------------------------------------

    incident = update_stage(incident)

    # -------------------------------------------------
    # 10. RETURN INTELLIGENCE RESULT
    # -------------------------------------------------

    return {
        "action": "UPDATED",
        "incident": incident,
        "changes": changes,
        "match_score": match_result["score"]
    }