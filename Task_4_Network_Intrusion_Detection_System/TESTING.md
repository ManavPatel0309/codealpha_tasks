# ITACHI NIDS – Testing and Validation Report

## 1. Testing Overview

Testing was performed in a Kali Linux virtual machine to verify network detection, alert generation, incident logging, duplicate prevention and dashboard functionality.

All network tests were conducted using authorized test traffic.

## 2. Environment

| Component | Configuration |
|---|---|
| Operating System | Kali Linux |
| Network Interface | eth0 |
| Suricata Version | 8.0.8 |
| Python | 3.14.6 |
| Dashboard | Streamlit |
| Monitoring Log | `/var/log/suricata/eve.json` |
| Incident Storage | `data/incidents.jsonl` |

## 3. Detection Rule Testing

### Test 1 – ICMP Echo Request

Command:

```bash
ping -c 3 1.1.1.1
```

Expected result:
- ICMP traffic is generated.
- Suricata detects ICMP Echo Requests.
- An alert is written to EVE JSON.
- The alert is available in the dashboard.

Observed result: Successful. ICMP test traffic was detected using SID 1000001.

### Test 2 – TCP SYN Connection

Command:

```bash
curl -I --connect-timeout 10 https://example.com
```

Expected result:
- TCP connection traffic is generated.
- Suricata detects matching TCP SYN packets.
- An alert is written to EVE JSON.

Observed result: Successful. TCP SYN activity was detected using SID 1000002. The HTTP request returned HTTP/2 200 during testing.

### Test 3 – DNS Query

Command:

```bash
nslookup example.com 1.1.1.1
```

Expected result:
- DNS query traffic is generated.
- Suricata detects matching UDP traffic on destination port 53.
- An alert is written to EVE JSON.

Observed result: Successful. DNS activity was detected using SID 1000003.

## 4. Incident Management Testing

### Test 4 – Incident Logging

A sample security alert was submitted to the incident response module.

Observed result: Incident successfully recorded in JSONL format with source IP, destination IP, protocol, signature, severity, priority and recommendation.

### Test 5 – Duplicate Prevention

The same sample alert was processed twice.

| Execution | Expected new incidents |
|---|---:|
| First execution | 1 |
| Second execution | 0 |

Observed result: Successful. The first execution recorded one incident, while the second execution recorded zero new incidents.

### Test 6 – Incident Status Management

The status of an existing incident was changed through the Python incident management functions.

Observed result:
- Open to Investigating: Successful.
- Investigating to Resolved: Successful.
- Status counts updated correctly.

### Test 7 – Dashboard Integration

The Streamlit dashboard was tested for:
- Security overview metrics.
- Severity classification.
- Protocol distribution.
- Source IP analysis.
- Alert search and filtering.
- Alert timeline.
- Response recommendations.
- Incident history.
- Incident status controls.
- CSV report export.

Observed result: Dashboard launched successfully and the listed features were visible during testing.

## 5. Test Summary

| Test | Result |
|---|---|
| ICMP detection | PASS |
| TCP SYN detection | PASS |
| DNS detection | PASS |
| Incident logging | PASS |
| Duplicate prevention | PASS |
| Incident status updates | PASS |
| Dashboard integration | PASS |
| CSV export | Previously verified |

## 6. Limitations

- The tests verify detection of selected traffic patterns, not every possible intrusion.
- The custom detection rules use alert actions.
- The system does not automatically block network traffic.
- Test traffic was generated within an authorized lab environment.
- Results depend on the configured network interface and Suricata rules.

## 7. Conclusion

The testing process verified that ITACHI NIDS can detect the configured ICMP, TCP SYN and DNS traffic patterns, record incidents, prevent duplicate records and provide an interactive monitoring dashboard with incident status management.
