
import json
from pathlib import Path
from datetime import datetime, timezone

INCIDENT_LOG = Path("data/incidents.jsonl")


def recommend_response(alert):
    """Generate a response recommendation for a Suricata alert."""

    signature = str(alert.get("signature", "")).lower()
    severity = int(alert.get("severity") or 3)

    if "icmp" in signature:
        recommendation = (
            "Review ICMP activity and check whether the source "
            "and destination are authorized."
        )
    elif "tcp syn" in signature:
        recommendation = (
            "Review repeated TCP SYN activity and investigate "
            "the destination port and connection pattern."
        )
    elif "dns" in signature:
        recommendation = (
            "Review DNS requests and verify the queried domain "
            "and destination resolver."
        )
    else:
        recommendation = (
            "Investigate the alert, verify the source and destination, "
            "and review related network activity."
        )

    if severity == 1:
        priority = "High"
    elif severity == 2:
        priority = "Medium"
    else:
        priority = "Low"

    return {
        "priority": priority,
        "recommendation": recommendation,
        "status": "Open"
    }


def get_alert_key(alert):
    """Create a stable identifier for a detected Suricata event."""

    return "|".join([
        str(alert.get("timestamp", "")),
        str(alert.get("source_ip", "")),
        str(alert.get("destination_ip", "")),
        str(alert.get("protocol", "")),
        str(alert.get("signature_id", "")),
        str(alert.get("signature", ""))
    ])


def load_recorded_alert_keys():
    """Read identifiers of previously recorded alerts."""

    recorded_keys = set()

    if not INCIDENT_LOG.exists():
        return recorded_keys

    with INCIDENT_LOG.open("r", encoding="utf-8") as file:
        for line in file:
            try:
                incident = json.loads(line)
                key = incident.get("alert_key")

                if key:
                    recorded_keys.add(key)

            except json.JSONDecodeError:
                continue

    return recorded_keys


def log_incident(alert):
    """Save one alert and its recommended response."""

    INCIDENT_LOG.parent.mkdir(parents=True, exist_ok=True)

    incident = {
        "recorded_at": datetime.now(timezone.utc).isoformat(),
        "event_timestamp": alert.get("timestamp"),
        "alert_key": get_alert_key(alert),
        "source_ip": alert.get("source_ip"),
        "destination_ip": alert.get("destination_ip"),
        "protocol": alert.get("protocol"),
        "signature": alert.get("signature"),
        "signature_id": alert.get("signature_id"),
        "severity": alert.get("severity"),
        **recommend_response(alert)
    }

    with INCIDENT_LOG.open("a", encoding="utf-8") as file:
        file.write(json.dumps(incident) + "\n")

    return incident


def log_new_alerts(alerts):
    """Record only alerts that have not previously been logged."""

    recorded_keys = load_recorded_alert_keys()
    new_incidents = []

    for alert in alerts:
        # A real Suricata event must have a timestamp.
        if not alert.get("timestamp"):
            continue

        alert_key = get_alert_key(alert)

        if alert_key in recorded_keys:
            continue

        incident = log_incident(alert)
        new_incidents.append(incident)

        # Prevent duplicates within the same batch.
        recorded_keys.add(alert_key)

    return new_incidents

def update_incident_status(alert_key, new_status):
    """Update the status of an existing incident."""

    allowed_statuses = ["Open", "Investigating", "Resolved"]

    if new_status not in allowed_statuses:
        raise ValueError("Invalid incident status.")

    if not INCIDENT_LOG.exists():
        return False

    incidents = []

    with INCIDENT_LOG.open("r", encoding="utf-8") as file:
        for line in file:
            try:
                incident = json.loads(line)

                if incident.get("alert_key") == alert_key:
                    incident["status"] = new_status
                    incident["updated_at"] = (
                        datetime.now(timezone.utc).isoformat()
                    )

                incidents.append(incident)

            except json.JSONDecodeError:
                continue

    with INCIDENT_LOG.open("w", encoding="utf-8") as file:
        for incident in incidents:
            file.write(json.dumps(incident) + "\n")

    return any(
        incident.get("alert_key") == alert_key
        for incident in incidents
    )


def get_incident_status_counts():
    """Return the number of incidents in each status."""

    counts = {
        "Open": 0,
        "Investigating": 0,
        "Resolved": 0
    }

    if not INCIDENT_LOG.exists():
        return counts

    with INCIDENT_LOG.open("r", encoding="utf-8") as file:
        for line in file:
            try:
                incident = json.loads(line)
                status = incident.get("status", "Open")

                if status in counts:
                    counts[status] += 1

            except json.JSONDecodeError:
                continue

    return counts
