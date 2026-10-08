from change_radar import detect_changes


old_state = {
    "people_affected": 6,
    "severity": "MEDIUM",
    "urgency": "MEDIUM",
    "vulnerability": None,
    "status": "ACTIVE"
}


new_state = {
    "people_affected": 10,
    "severity": "HIGH",
    "urgency": "HIGH",
    "vulnerability": "People trapped",
    "status": "RESCUE IN PROGRESS"
}


changes = detect_changes(
    old_state,
    new_state
)


print("\nCHANGE RADAR")
print("-------------")

for change in changes:
    print(
        change["type"],
        "→",
        change["message"]
    )