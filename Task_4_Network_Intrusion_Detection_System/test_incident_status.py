
import json

from response.incident_response import (
    update_incident_status,
    get_incident_status_counts,
    INCIDENT_LOG
)

# Find the first incident that has an alert_key
first_incident = None

with INCIDENT_LOG.open("r", encoding="utf-8") as file:
    for line in file:
        try:
            incident = json.loads(line)

            if incident.get("alert_key"):
                first_incident = incident
                break

        except json.JSONDecodeError:
            continue

if first_incident is None:
    print("No incident with alert_key found.")
    raise SystemExit(1)

alert_key = first_incident["alert_key"]

print("Original status:", first_incident.get("status", "Open"))

success = update_incident_status(
    alert_key,
    "Investigating"
)

print("Update successful:", success)
print("Updated counts:", get_incident_status_counts())

success = update_incident_status(
    alert_key,
    "Resolved"
)

print("Resolved successfully:", success)
print("Final counts:", get_incident_status_counts())
