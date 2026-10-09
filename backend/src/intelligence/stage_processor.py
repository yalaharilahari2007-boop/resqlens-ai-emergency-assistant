def determine_stage(incident):
    """
    Determine the current stage of an incident.

    Stages:
    INITIAL
    ESCALATION
    RESCUE
    RESOLVED
    """

    status = incident.get("status", "ACTIVE")

    # Resolved has the highest priority
    if status == "RESOLVED":
        return "RESOLVED"

    # Rescue operation has started
    if status == "RESCUE IN PROGRESS":
        return "RESCUE"

    # Escalation indicators
    people_affected = incident.get("people_affected", 0)
    severity = incident.get("severity", "").upper()
    urgency = incident.get("urgency", "").upper()
    vulnerability = incident.get("vulnerability")

    if (
        people_affected > 0
        and (
            severity == "HIGH"
            or urgency == "HIGH"
            or vulnerability
        )
    ):
        return "ESCALATION"

    # Default stage for a newly detected incident
    return "INITIAL"


def update_stage(incident):
    """
    Add the current stage to the incident.
    """

    incident["stage"] = determine_stage(incident)

    return incident