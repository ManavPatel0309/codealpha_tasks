
from response.incident_response import log_incident

test_alert = {
    "source_ip": "10.0.2.15",
    "destination_ip": "1.1.1.1",
    "protocol": "TCP",
    "signature": "ITACHI NIDS - TCP SYN Connection Detected",
    "signature_id": 1000002,
    "severity": 3
}

incident = log_incident(test_alert)

print("\n===== ITACHI NIDS INCIDENT TEST =====")
print("Source IP:", incident["source_ip"])
print("Destination IP:", incident["destination_ip"])
print("Protocol:", incident["protocol"])
print("Priority:", incident["priority"])
print("Recommendation:", incident["recommendation"])
print("Status:", incident["status"])
print("\nIncident logged successfully!")
