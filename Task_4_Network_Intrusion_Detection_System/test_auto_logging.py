from response.incident_response import log_new_alerts

test_alert = {
    "timestamp": "2026-12-09T16:00:00+05:30",
    "source_ip": "10.0.2.15",
    "destination_ip": "1.1.1.1",
    "protocol": "ICMP",
    "signature": "ITACHI NIDS - ICMP Echo Request Detected",
    "signature_id": 1000001,
    "severity": 3
}

print("\n===== ITACHI NIDS AUTO LOGGING TEST =====")

first_run = log_new_alerts([test_alert])
print("First run - New incidents:", len(first_run))

second_run = log_new_alerts([test_alert])
print("Second run - New incidents:", len(second_run))

if len(first_run) == 1 and len(second_run) == 0:
    print("\nSUCCESS: Duplicate prevention is working!")
else:
    print("\nTEST FAILED: Check the incident logger.")
