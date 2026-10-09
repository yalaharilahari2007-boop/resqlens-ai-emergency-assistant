from datetime import datetime


def create_incident_memory(incident):
    """
    Create the initial memory for a new incident.
    """

    return {
        "incident_id": incident["incident_id"],
        "what_happened": incident.get("description", ""),
        "what_is_known": {
            "incident_type": incident.get("incident_type"),
            "location": incident.get("location"),
            "people_affected": incident.get("people_affected", 0),
            "severity": incident.get("severity"),
            "urgency": incident.get("urgency"),
            "vulnerability": incident.get("vulnerability"),
            "primary_resource": incident.get("primary_resource")
        },
        "what_changed": [],
        "evidence": [
            {
                "timestamp": incident.get(
                    "timestamp",
                    datetime.now().isoformat()
                ),
                "evidence": incident.get("evidence", "")
            }
        ]
    }


def update_incident_memory(memory, new_signal):
    """
    Update incident memory when a new signal arrives.
    """

    changes = []

    old_people = memory["what_is_known"].get(
        "people_affected", 0
    )

    new_people = new_signal.get(
        "people_affected",
        old_people
    )

    if new_people > old_people:

        changes.append({
            "type": "PEOPLE_INCREASED",
            "old_value": old_people,
            "new_value": new_people
        })

    old_severity = memory["what_is_known"].get(
        "severity"
    )

    new_severity = new_signal.get(
        "severity",
        old_severity
    )

    if (
        new_severity
        and old_severity
        and new_severity != old_severity
    ):

        changes.append({
            "type": "SEVERITY_CHANGED",
            "old_value": old_severity,
            "new_value": new_severity
        })

    old_vulnerability = memory["what_is_known"].get(
        "vulnerability"
    )

    new_vulnerability = new_signal.get(
        "vulnerability",
        old_vulnerability
    )

    if (
        new_vulnerability
        and new_vulnerability != old_vulnerability
    ):

        changes.append({
            "type": "NEW_VULNERABILITY",
            "old_value": old_vulnerability,
            "new_value": new_vulnerability
        })

    memory["what_is_known"].update({
        "people_affected": new_people,
        "severity": new_severity,
        "vulnerability": new_vulnerability,
        "urgency": new_signal.get(
            "urgency",
            memory["what_is_known"].get("urgency")
        ),
        "primary_resource": new_signal.get(
            "primary_resource",
            memory["what_is_known"].get("primary_resource")
        )
    })

    if new_signal.get("evidence"):

        memory["evidence"].append({
            "timestamp": new_signal.get(
                "timestamp",
                datetime.now().isoformat()
            ),
            "evidence": new_signal["evidence"]
        })

    memory["what_changed"].extend(changes)

    return memory