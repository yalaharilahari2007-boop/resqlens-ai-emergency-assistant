from datetime import datetime


def get_hour_bucket(timestamp):
    """
    Convert a timestamp into an hourly bucket.

    Example:
    2026-10-08 09:37 → 2026-10-08 09:00
    """

    if isinstance(timestamp, str):
        timestamp = datetime.fromisoformat(timestamp)

    return timestamp.replace(
        minute=0,
        second=0,
        microsecond=0
    )


def generate_hourly_summary(incidents, hour):
    """
    Generate a summary for one hour of incident activity.
    """

    hour_bucket = get_hour_bucket(hour)

    new_incidents = 0
    escalated_incidents = 0
    rescue_started = 0
    resolved_incidents = 0
    people_affected = 0
    high_priority = 0

    for incident in incidents:

        timestamp = incident.get("timestamp")

        if not timestamp:
            continue

        incident_hour = get_hour_bucket(timestamp)

        if incident_hour != hour_bucket:
            continue

        status = incident.get("status", "")
        stage = incident.get("stage", "")
        urgency = incident.get("urgency", "").upper()
        severity = incident.get("severity", "").upper()

        # New incident
        if incident.get("is_new", False):
            new_incidents += 1

        # Escalation
        if stage == "ESCALATION":
            escalated_incidents += 1

        # Rescue started
        if status == "RESCUE IN PROGRESS":
            rescue_started += 1

        # Resolved
        if status == "RESOLVED":
            resolved_incidents += 1

        # People affected
        people_affected += incident.get(
            "people_affected",
            0
        )

        # High priority
        if urgency == "HIGH" or severity == "HIGH":
            high_priority += 1

    return {
        "hour": hour_bucket.strftime(
            "%Y-%m-%d %H:%M"
        ),
        "new_incidents": new_incidents,
        "escalated_incidents": escalated_incidents,
        "rescue_started": rescue_started,
        "resolved_incidents": resolved_incidents,
        "people_affected": people_affected,
        "high_priority": high_priority
    }