from intelligence_pipeline import process_signal


existing_incidents = []


signal_1 = {
    "incident_id": "INC-1001",
    "incident_type": "Fire",
    "location": "Central Market",
    "latitude": 12.9716,
    "longitude": 77.5946,
    "people_affected": 6,
    "severity": "MEDIUM",
    "urgency": "MEDIUM",
    "vulnerability": None,
    "primary_resource": "Fire Rescue",
    "evidence": "Fire reported near Central Market",
    "timestamp": "2026-10-08T09:10:00"
}


result_1 = process_signal(
    signal_1,
    existing_incidents
)

print("\nSIGNAL 1")
print("--------")
print("Action:", result_1["action"])
print(
    "Incident:",
    result_1["incident"]["incident_id"]
)
print(
    "Stage:",
    result_1["incident"]["stage"]
)


signal_2 = {
    "incident_id": "SIGNAL-002",
    "incident_type": "Fire",
    "location": "Central Market",
    "latitude": 12.9718,
    "longitude": 77.5948,
    "people_affected": 10,
    "severity": "HIGH",
    "urgency": "HIGH",
    "vulnerability": "People trapped",
    "primary_resource": "Fire Rescue",
    "evidence": "Ten people trapped inside the building",
    "timestamp": "2026-10-08T09:25:00"
}


result_2 = process_signal(
    signal_2,
    existing_incidents
)

print("\nSIGNAL 2")
print("--------")
print("Action:", result_2["action"])
print(
    "Incident:",
    result_2["incident"]["incident_id"]
)
print(
    "Stage:",
    result_2["incident"]["stage"]
)

print("\nCHANGES")
print("-------")

for change in result_2["changes"]:
    print(
        change["type"],
        "→",
        change["message"]
    )