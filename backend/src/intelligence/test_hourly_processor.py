from hourly_processor import generate_hourly_summary


incidents = [
    {
        "timestamp": "2026-10-08T09:10:00",
        "is_new": True,
        "stage": "INITIAL",
        "status": "ACTIVE",
        "people_affected": 5,
        "urgency": "MEDIUM",
        "severity": "MEDIUM"
    },
    {
        "timestamp": "2026-10-08T09:25:00",
        "is_new": True,
        "stage": "ESCALATION",
        "status": "ACTIVE",
        "people_affected": 10,
        "urgency": "HIGH",
        "severity": "HIGH"
    },
    {
        "timestamp": "2026-10-08T09:40:00",
        "is_new": False,
        "stage": "RESCUE",
        "status": "RESCUE IN PROGRESS",
        "people_affected": 8,
        "urgency": "HIGH",
        "severity": "HIGH"
    },
    {
        "timestamp": "2026-10-08T09:50:00",
        "is_new": False,
        "stage": "RESOLVED",
        "status": "RESOLVED",
        "people_affected": 4,
        "urgency": "LOW",
        "severity": "MEDIUM"
    },
    {
        "timestamp": "2026-10-08T10:15:00",
        "is_new": True,
        "stage": "INITIAL",
        "status": "ACTIVE",
        "people_affected": 3,
        "urgency": "LOW",
        "severity": "LOW"
    }
]


summary = generate_hourly_summary(
    incidents,
    "2026-10-08T09:00:00"
)


print("\nHOURLY PULSE")
print("------------")

for key, value in summary.items():
    print(f"{key}: {value}")