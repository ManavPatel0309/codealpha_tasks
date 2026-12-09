# ITACHI NIDS – System Architecture

## 1. Introduction

ITACHI NIDS (Network Intrusion Detection System) is a network monitoring and intrusion detection project developed using Suricata, Python and Streamlit.

The system captures and analyzes network traffic, detects activity matching configured security rules, records incidents and displays monitoring information through a dashboard.

## 2. System Architecture

```text
             Network Traffic
                    |
                    v
             Suricata Engine
                    |
                    v
           Detection Rule Engine
                    |
                    v
             EVE JSON Logs
                    |
                    v
             Python Parser
                    |
                    v
          Incident Response Module
                    |
          +---------+---------+
          |                   |
          v                   v
    Incident Logger     Recommendations
          |                   |
          v                   |
     incidents.jsonl          |
          |                   |
          +---------+---------+
                    |
                    v
            Streamlit Dashboard
                    |
          +---------+----------+
          |         |          |
          v         v          v
       Analytics  Incident   CSV Reports
                  Management
```

## 3. Main Components

### 3.1 Suricata Detection Engine

Suricata monitors network traffic through the configured network interface.

Responsibilities:
- Inspect network packets.
- Apply custom detection rules.
- Load Emerging Threats Open rules.
- Generate alert events.
- Write event information to EVE JSON.

### 3.2 Custom Detection Rules

The project contains three custom detection rules.

| SID | Detection | Protocol |
|---|---|---|
| 1000001 | ICMP Echo Request | ICMP |
| 1000002 | TCP SYN Connection | TCP |
| 1000003 | DNS Query | UDP |

These rules use alert actions and are designed for detection and monitoring.

### 3.3 EVE JSON Logging

Suricata stores structured event information in:

`/var/log/suricata/eve.json`

The application uses these logs as its alert data source.

### 3.4 Python Alert Parser

File: `dashboard/ids_parser.py`

Responsibilities:
- Read EVE JSON events.
- Identify alert events.
- Extract timestamps.
- Extract source and destination IP addresses.
- Extract protocol, signature, SID and severity.
- Return alert information for dashboard analysis.

### 3.5 Incident Response Module

File: `response/incident_response.py`

Responsibilities:
- Generate response recommendations.
- Classify incident priority.
- Generate unique alert identifiers.
- Prevent duplicate incident records.
- Store incidents in JSONL format.
- Update incident statuses.

Supported incident statuses:
- Open
- Investigating
- Resolved

### 3.6 Streamlit Dashboard

File: `dashboard/app.py`

Dashboard responsibilities:
- Display security overview metrics.
- Visualize severity distribution.
- Display protocol distribution.
- Analyze source IP addresses.
- Search and filter alerts.
- Display alert timelines.
- Show response recommendations.
- Manage incident statuses.
- Export security reports as CSV.

## 4. Data Flow

1. Network traffic reaches the monitored interface.
2. Suricata inspects packets.
3. Detection rules identify matching traffic.
4. Suricata writes alert events to EVE JSON.
5. Python reads and processes the alert events.
6. The incident response module generates recommendations.
7. New incidents are stored in `data/incidents.jsonl`.
8. Duplicate alert keys are skipped.
9. Streamlit displays alerts and incident information.
10. Analysts can update incident statuses through the dashboard.

## 5. Data Storage

| File | Purpose |
|---|---|
| `/var/log/suricata/eve.json` | Suricata event records |
| `data/incidents.jsonl` | Recorded security incidents |
| `requirements.txt` | Python dependencies |
| `README.md` | Project overview and setup instructions |

Incident records use JSON Lines format, with one JSON object per line.

## 6. Technology Architecture

| Layer | Technology |
|---|---|
| Operating System | Kali Linux |
| Network Monitoring | Suricata |
| Detection Rules | Suricata rules |
| Log Format | EVE JSON |
| Backend Processing | Python |
| Data Analysis | Pandas |
| Dashboard | Streamlit |
| Visualization | Plotly |
| Incident Storage | JSONL |

## 7. Security Limitations

- The current implementation is an Intrusion Detection System, not an Intrusion Prevention System.
- Custom rules use `alert`, not `drop`.
- The incident response module provides recommendations and status tracking.
- It does not automatically block network connections.
- Detection depends on configured rules and the traffic visible to the monitored interface.

## 8. Conclusion

ITACHI NIDS combines network monitoring, rule-based detection, Python log processing, incident management and interactive visualization.

The architecture provides a foundation for understanding network security monitoring and developing practical intrusion detection capabilities.
