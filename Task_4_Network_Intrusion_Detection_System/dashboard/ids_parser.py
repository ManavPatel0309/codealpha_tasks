import json
from pathlib import Path

import pandas as pd

EVE_LOG = Path("/var/log/suricata/eve.json")


def load_alerts(log_path=EVE_LOG):
    """Load Suricata EVE alert events into a pandas DataFrame."""
    alerts = []
    log_path = Path(log_path)

    if not log_path.exists():
        print(f"Log file not found: {log_path}")
        return pd.DataFrame()

    try:
        with log_path.open("r", encoding="utf-8") as file:
            for line in file:
                try:
                    event = json.loads(line)
                    if event.get("event_type") != "alert":
                        continue

                    alert = event.get("alert", {})
                    alerts.append({
                        "timestamp": event.get("timestamp"),
                        "source_ip": event.get("src_ip"),
                        "source_port": event.get("src_port"),
                        "destination_ip": event.get("dest_ip"),
                        "destination_port": event.get("dest_port"),
                        "protocol": event.get("proto"),
                        "app_proto": event.get("app_proto"),
                        "signature": alert.get("signature"),
                        "signature_id": alert.get("signature_id"),
                        "severity": alert.get("severity"),
                        "action": alert.get("action"),
                        "category": alert.get("category"),
                        "flow_id": event.get("flow_id"),
                    })
                except json.JSONDecodeError:
                    continue
    except PermissionError:
        print("Permission denied. Check access to the Suricata log.")
        return pd.DataFrame()
    except OSError as exc:
        print(f"Unable to read Suricata log: {exc}")
        return pd.DataFrame()

    return pd.DataFrame(alerts)
