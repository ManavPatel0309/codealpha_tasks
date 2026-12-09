# ITACHI NIDS – Network Intrusion Detection System

## CodeAlpha Cyber Security Internship – Task 4

**Project Report**

| Detail | Information |
|---|---|
| Project Name | ITACHI NIDS – Network Intrusion Detection System |
| Internship | CodeAlpha Cyber Security Internship |
| Task | Task 4 – Network Intrusion Detection System |
| Developer | Manav Patel |
| Operating System | Kali Linux |
| Programming Language | Python |
| Detection Engine | Suricata |
| Dashboard | Streamlit |

---

## 1. Abstract

ITACHI NIDS is a network-based intrusion detection system developed using Suricata, Python and Streamlit.

The project monitors network traffic and identifies activity matching configured detection rules. Suricata generates structured security events in EVE JSON format. Python processes these events and records new security incidents.

The application provides an interactive dashboard for monitoring alerts, analyzing network protocols, viewing incident priorities and managing incident statuses.

The main objective is to demonstrate practical network security monitoring, rule-based intrusion detection and incident management in an authorized laboratory environment.

## 2. Introduction

Network security is an important part of protecting computer systems and digital infrastructure.

Network Intrusion Detection Systems help security administrators monitor network traffic and identify potentially suspicious activity.

ITACHI NIDS uses Suricata to inspect network traffic and detect selected network patterns. Python processes the generated alerts, while Streamlit provides a visual interface for security monitoring.

The project was developed as part of the CodeAlpha Cyber Security Internship, Task 4.

## 3. Problem Statement

Network administrators need effective methods to monitor network traffic and identify suspicious activity.

Without appropriate monitoring, potentially suspicious network events may be difficult to identify and investigate.

The proposed system addresses this requirement by providing:

- Network traffic monitoring.
- Rule-based detection.
- Security alert generation.
- Incident recording.
- Duplicate incident prevention.
- Response recommendations.
- Incident status management.
- Security monitoring visualization.

## 4. Project Objectives

The main objectives are:

1. Implement a network-based intrusion detection system.
2. Configure Suricata for network monitoring.
3. Develop custom detection rules.
4. Monitor ICMP, TCP SYN and DNS activity.
5. Process Suricata EVE JSON events using Python.
6. Automatically record new incidents.
7. Prevent duplicate incident records.
8. Generate response recommendations.
9. Build an interactive security dashboard.
10. Implement incident status management.

## 5. Technologies and Tools

| Technology | Application |
|---|---|
| Kali Linux | Development and testing environment |
| Suricata | Network intrusion detection |
| Python | Backend processing |
| Streamlit | Interactive dashboard |
| Pandas | Alert data processing |
| Plotly | Data visualization |
| EVE JSON | Security event storage |
| Git | Version control |
| GitHub | Project hosting |

## 6. System Architecture

The application follows this processing flow:

```text
Network Traffic
      |
      v
Suricata Detection Engine
      |
      v
Custom Detection Rules
      |
      v
EVE JSON Logs
      |
      v
Python Alert Parser
      |
      v
Incident Response Module
      |
      +-------------------+
      |                   |
      v                   v
Incident Logging    Response Recommendations
      |                   |
      v                   |
Incident History          |
      |                   |
      +---------+---------+
                |
                v
        Streamlit Dashboard
                |
                v
       Security Monitoring
```

## 7. Detection Rule Implementation

Three custom detection rules were configured.

### Rule 1 – ICMP Echo Request Detection

- SID: 1000001
- Protocol: ICMP
- Purpose: Detect ICMP Echo Request traffic.

### Rule 2 – TCP SYN Connection Detection

- SID: 1000002
- Protocol: TCP
- Purpose: Detect TCP SYN connection attempts.
- Threshold: One alert per source IP within a 10-second period.

### Rule 3 – DNS Query Detection

- SID: 1000003
- Protocol: UDP
- Purpose: Detect DNS queries directed to destination port 53.

The custom rules use the Suricata `alert` action. They detect and log matching traffic rather than blocking it.

## 8. System Implementation

### 8.1 Suricata Installation

Suricata was installed and configured in Kali Linux.

Emerging Threats Open rules were updated using:

```bash
sudo suricata-update
```

The local detection rules were configured in:

`/etc/suricata/rules/local.rules`

The configuration was validated using Suricata's test mode.

### 8.2 Alert Processing

The Python alert parser reads Suricata EVE JSON events.

It extracts:
- Timestamp.
- Source IP address.
- Destination IP address.
- Protocol.
- Alert signature.
- Signature ID.
- Severity.
- Alert action.

### 8.3 Incident Response Module

The incident response module generates recommendations based on detected alert signatures.

It also:
- Assigns priority levels.
- Generates alert identifiers.
- Prevents duplicate incident records.
- Stores incidents in JSONL format.
- Updates incident statuses.

### 8.4 Dashboard Development

The Streamlit dashboard provides:

- Security overview metrics.
- Severity classification.
- Protocol distribution.
- Source IP analysis.
- Alert search and filtering.
- Alert timeline.
- Response recommendations.
- Incident history.
- Incident status controls.
- CSV security report export.

## 9. Incident Management

The system supports three incident statuses:

| Status | Description |
|---|---|
| Open | Incident requires review |
| Investigating | Incident is being investigated |
| Resolved | Investigation has been marked resolved |

Incident records are stored in:

`data/incidents.jsonl`

Each recorded incident includes relevant alert information, priority, recommendation and status.

## 10. Testing and Validation

The following tests were performed in the Kali Linux laboratory environment.

| Test | Command | Result |
|---|---|---|
| ICMP detection | `ping -c 3 1.1.1.1` | Successful |
| DNS detection | `nslookup example.com 1.1.1.1` | Successful |
| TCP detection | `curl -I https://example.com` | Successful |
| Incident logging | Python test script | Successful |
| Duplicate prevention | Repeated alert processing | Successful |
| Status management | Open to Investigating to Resolved | Successful |
| Dashboard | Streamlit application | Successful |

The tests verified the configured detection rules and the incident management functionality.

## 11. Results

The completed application successfully demonstrated:

- Detection of selected ICMP, TCP SYN and DNS traffic.
- Suricata alert generation.
- Python-based alert processing.
- Automatic incident recording.
- Duplicate incident prevention.
- Priority classification.
- Response recommendation generation.
- Incident status updates.
- Interactive dashboard visualization.
- CSV report export.

The system was tested using authorized network traffic in a Kali Linux virtual machine.

## 12. Project Limitations

- The system currently operates as an Intrusion Detection System, not an Intrusion Prevention System.
- Custom rules use alert actions and do not automatically block network traffic.
- Response recommendations provide investigation guidance.
- Detection is limited to configured rules and traffic visible to the monitored interface.
- The current incident storage uses a local JSONL file rather than a centralized database.
- The project is primarily designed for a laboratory environment.

## 13. Future Enhancements

Possible future improvements include:

1. Integration with a centralized database.
2. Advanced threat detection rules.
3. Authentication and role-based dashboard access.
4. Incident investigation notes.
5. Advanced network traffic analytics.
6. Email or notification-based alerts.
7. More detailed reporting.
8. Deployment on a dedicated monitoring server.

## 14. Conclusion

ITACHI NIDS demonstrates the practical implementation of a network-based intrusion detection system using Suricata, Python and Streamlit.

The project combines network monitoring, custom detection rules, structured event processing, automatic incident recording and interactive security visualization.

It also provides practical experience in network security monitoring, Python development, incident management and cybersecurity testing.

The project successfully demonstrates the core functionality of a rule-based NIDS in an authorized laboratory environment.

---

## 15. Developer Information

**Manav Patel**

MSc. IT Student  
GLS University

GitHub: https://github.com/ManavPatel0309

**Internship:** CodeAlpha Cyber Security Internship

**Project:** Task 4 – Network Intrusion Detection System

**Project Name:** ITACHI NIDS

---

*ITACHI NIDS – Monitor. Detect. Investigate.*
