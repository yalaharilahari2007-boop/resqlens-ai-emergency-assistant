from stage_processor import determine_stage


test_incidents = [
    {
        "name": "New incident",
        "status": "ACTIVE",
        "people_affected": 0,
        "severity": "LOW",
        "urgency": "LOW",
        "vulnerability": None
    },
    {
        "name": "Incident escalating",
        "status": "ACTIVE",
        "people_affected": 10,
        "severity": "HIGH",
        "urgency": "HIGH",
        "vulnerability": "People trapped"
    },
    {
        "name": "Rescue started",
        "status": "RESCUE IN PROGRESS",
        "people_affected": 10,
        "severity": "HIGH",
        "urgency": "HIGH",
        "vulnerability": "People trapped"
    },
    {
        "name": "Incident resolved",
        "status": "RESOLVED",
        "people_affected": 10,
        "severity": "HIGH",
        "urgency": "HIGH",
        "vulnerability": "People trapped"
    }
]


print("\nSTAGE PROCESSOR")
print("----------------")

for incident in test_incidents:

    stage = determine_stage(incident)

    print(
        incident["name"],
        "→",
        stage
    )