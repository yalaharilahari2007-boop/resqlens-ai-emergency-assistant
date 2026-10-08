def detect_changes(old_state, new_state):
    """
    Compare the previous incident state with the new state
    and return important changes.
    """

    changes = []

    # People affected increased
    old_people = old_state.get("people_affected", 0)
    new_people = new_state.get("people_affected", old_people)

    if new_people > old_people:
        changes.append({
            "type": "PEOPLE_INCREASED",
            "old_value": old_people,
            "new_value": new_people,
            "message": f"People affected increased from {old_people} to {new_people}"
        })

    # Severity changed
    old_severity = old_state.get("severity")
    new_severity = new_state.get("severity", old_severity)

    if (
        old_severity
        and new_severity
        and old_severity != new_severity
    ):
        changes.append({
            "type": "SEVERITY_CHANGED",
            "old_value": old_severity,
            "new_value": new_severity,
            "message": f"Severity changed from {old_severity} to {new_severity}"
        })

    # Urgency changed
    old_urgency = old_state.get("urgency")
    new_urgency = new_state.get("urgency", old_urgency)

    if (
        old_urgency
        and new_urgency
        and old_urgency != new_urgency
    ):
        changes.append({
            "type": "URGENCY_CHANGED",
            "old_value": old_urgency,
            "new_value": new_urgency,
            "message": f"Urgency changed from {old_urgency} to {new_urgency}"
        })

    # New vulnerability
    old_vulnerability = old_state.get("vulnerability")
    new_vulnerability = new_state.get(
        "vulnerability",
        old_vulnerability
    )

    if new_vulnerability and new_vulnerability != old_vulnerability:
        changes.append({
            "type": "NEW_VULNERABILITY",
            "old_value": old_vulnerability,
            "new_value": new_vulnerability,
            "message": f"New vulnerability detected: {new_vulnerability}"
        })

    # Rescue started
    old_status = old_state.get("status")
    new_status = new_state.get("status", old_status)

    if (
        new_status == "RESCUE IN PROGRESS"
        and old_status != "RESCUE IN PROGRESS"
    ):
        changes.append({
            "type": "RESCUE_STARTED",
            "old_value": old_status,
            "new_value": new_status,
            "message": "Rescue operation has started"
        })

    # Incident resolved
    if (
        new_status == "RESOLVED"
        and old_status != "RESOLVED"
    ):
        changes.append({
            "type": "INCIDENT_RESOLVED",
            "old_value": old_status,
            "new_value": new_status,
            "message": "Incident has been resolved"
        })

    return changes