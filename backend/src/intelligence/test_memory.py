from incident_memory import (
    create_incident_memory,
    update_incident_memory
)


initial_incident = {
    "incident_id": "INC-1001",
    "incident_type": "Fire",
    "location": "Central Market",
    "people_affected": 6,
    "severity": "MEDIUM",
    "urgency": "MEDIUM",
    "vulnerability": None,
    "primary_resource": "Fire Rescue",
    "description": "Fire reported near Central Market",
    "evidence": "Smoke and fire reported",
    "timestamp": "2026-10-08T09:10:00"
}


new_signal = {
    "people_affected": 10,
    "severity": "HIGH",
    "urgency": "HIGH",
    "vulnerability": "People trapped",
    "primary_resource": "Fire Rescue",
    "evidence": "Ten people are trapped inside",
    "timestamp": "2026-10-08T09:25:00"
}


memory = create_incident_memory(initial_incident)

memory = update_incident_memory(
    memory,
    new_signal
)


print("\nINCIDENT MEMORY")
print("----------------")

print("Incident ID:", memory["incident_id"])

print(
    "People affected:",
    memory["what_is_known"]["people_affected"]
)

print(
    "Severity:",
    memory["what_is_known"]["severity"]
)

print(
    "Vulnerability:",
    memory["what_is_known"]["vulnerability"]
)

print("\nCHANGES")
print("--------")

for change in memory["what_changed"]:
    print(change)

print("\nEVIDENCE")
print("--------")

for evidence in memory["evidence"]:
    print(evidence)