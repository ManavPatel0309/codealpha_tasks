# 🛡️ ITACHI NIDS – Network Intrusion Detection System

A real-time Network Intrusion Detection System (NIDS) built using **Suricata, Python and Streamlit**. The project monitors network traffic, detects suspicious activity using custom detection rules, records security incidents and provides an interactive security monitoring dashboard.

Developed as part of the **CodeAlpha Cyber Security Internship – Task 4**.

---

## 📌 Project Overview

ITACHI NIDS is designed to monitor network traffic and identify potentially suspicious network activity.

The system uses Suricata as its network intrusion detection engine. Detected events are stored in EVE JSON logs, processed using Python and displayed through a Streamlit dashboard.

It also provides incident logging, duplicate prevention, response recommendations and incident status management.

## ✨ Features

- Real-time network traffic monitoring using Suricata.
- Custom ICMP Echo Request detection.
- TCP SYN connection detection.
- DNS query detection.
- Emerging Threats Open rules integration.
- Automatic security incident logging.
- Duplicate incident prevention.
- High, Medium and Low priority classification.
- Security response recommendations.
- Incident status management:
  - Open
  - Investigating
  - Resolved
- Interactive security dashboard.
- Alert search and filtering.
- Source IP analysis.
- Protocol distribution charts.
- Alert timeline visualization.
- Incident history.
- CSV security report export.
- Automatic dashboard refresh.

## 🧰 Technologies Used

| Technology | Purpose |
|---|---|
| Kali Linux | Development and testing environment |
| Suricata | Network intrusion detection engine |
| Python | Log processing and incident management |
| Streamlit | Interactive security dashboard |
| Pandas | Data processing and analysis |
| Plotly | Security data visualization |
| EVE JSON | Suricata event logging |
| Git and GitHub | Version control and project hosting |

## 🏗️ Project Architecture

```text
Network Traffic
      |
      v
Suricata IDS Engine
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
      +--------------------+
      |                    |
      v                    v
Incident Logging      Recommendations
      |                    |
      v                    v
Incident History      Streamlit Dashboard
      |                    |
      +--------------------+
               |
               v
       Security Monitoring
```

## 📂 Project Structure

```text
CodeAlpha_Network_Intrusion_Detection_System/
│
├── dashboard/
│   ├── app.py
│   └── ids_parser.py
│
├── response/
│   ├── __init__.py
│   └── incident_response.py
│
├── data/
│   └── incidents.jsonl
│
├── docs/
│
├── screenshots/
│
├── test_response.py
├── test_auto_logging.py
├── test_incident_status.py
│
├── requirements.txt
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

```bash
cd CodeAlpha_Network_Intrusion_Detection_System
```

Replace `YOUR_GITHUB_REPOSITORY_URL` with your actual GitHub repository URL.

### 2. Create a Python virtual environment

```bash
python -m venv venv
```

Activate it:

```bash
source venv/bin/activate
```

### 3. Install Python dependencies

```bash
pip install -r requirements.txt
```

### 4. Install Suricata

On Kali Linux:

```bash
sudo apt update
sudo apt install suricata -y
```

Update the Suricata rules:

```bash
sudo suricata-update
```

### 5. Configure local detection rules

Create or edit:

```bash
sudo nano /etc/suricata/rules/local.rules
```

Add the project detection rules:

```text
alert icmp $HOME_NET any -> any any (msg:"ITACHI NIDS - ICMP Echo Request Detected"; itype:8; sid:1000001; rev:1;)

alert tcp $HOME_NET any -> any any (msg:"ITACHI NIDS - TCP SYN Connection Detected"; flags:S; flow:stateless; threshold:type limit, track by_src, count 1, seconds 10; sid:1000002; rev:2;)

alert udp $HOME_NET any -> any 53 (msg:"ITACHI NIDS - DNS Query Detected"; sid:1000003; rev:1;)
```

### 6. Validate the Suricata configuration

```bash
sudo suricata -T -c /etc/suricata/suricata.yaml -s /etc/suricata/rules/local.rules
```

### 7. Start Suricata monitoring

The example below uses the project's Kali network interface, `eth0`. Verify your interface before running it.

```bash
sudo suricata -c /etc/suricata/suricata.yaml -s /etc/suricata/rules/local.rules -i eth0
```

Keep Suricata running in its terminal.

### 8. Start the dashboard

Open another terminal:

```bash
cd ~/CodeAlpha_Network_Intrusion_Detection_System
```

```bash
source venv/bin/activate
```

```bash
streamlit run dashboard/app.py
```

Open the dashboard in your browser:

```text
http://localhost:8501
```

## 🔍 Detection Rules

| Rule SID | Detection | Protocol |
|---|---|---|
| 1000001 | ICMP Echo Request | ICMP |
| 1000002 | TCP SYN Connection | TCP |
| 1000003 | DNS Query | UDP |

The TCP SYN rule uses a source-based threshold to limit repeated alerts.

## 🧪 Testing

The project has been tested using authorized network traffic generated from the Kali Linux environment.

### ICMP Testing

```bash
ping -c 3 1.1.1.1
```

### DNS Testing

```bash
nslookup example.com 1.1.1.1
```

### TCP Testing

```bash
curl -I --connect-timeout 10 https://example.com
```

### Check Suricata alerts

```bash
sudo tail -f /var/log/suricata/eve.json
```

### Check recorded incidents

Run these commands from the project root:

```bash
wc -l data/incidents.jsonl
```

```bash
tail -n 5 data/incidents.jsonl
```

### Run Python tests

```bash
python test_response.py
```

```bash
python test_auto_logging.py
```

```bash
python test_incident_status.py
```

## 📊 Dashboard Modules

The Streamlit dashboard includes:

1. **Security Overview** – total alerts, unique source IPs, protocols and high-priority alerts.
2. **Severity Classification** – High, Medium and Low alert counts.
3. **Alert Analytics** – severity and protocol charts.
4. **Source IP Analysis** – alert counts by source IP.
5. **Security Alert Explorer** – search and filter detected alerts.
6. **Alert Timeline** – visualize alerts over time.
7. **Incident Response Center** – recommendations and priority classification.
8. **Incident History and Management** – manage incident statuses.
9. **CSV Report Export** – download filtered security alerts.

## 🛡️ Incident Response

When a new Suricata alert is detected:

1. The Python application reads the alert.
2. A unique alert key is generated.
3. Previously recorded alerts are checked.
4. New alerts are saved to `data/incidents.jsonl`.
5. A response recommendation and priority are assigned.
6. An analyst can update the incident status.

Available statuses:

- Open
- Investigating
- Resolved

## ⚠️ Project Limitations

- This project currently operates as an intrusion detection system, not an intrusion prevention system.
- Custom rules use `alert` actions and do not automatically block traffic.
- Response recommendations are guidance for investigation.
- Detection depends on configured rules and monitored network traffic.
- The dashboard reads local Suricata EVE JSON logs.

## 🔐 Security and Ethical Use

This project is intended for educational purposes, authorized security testing and network monitoring.

Only monitor networks and systems for which you have permission.

Do not use the project to access, scan or monitor unauthorized systems.

## 👨‍💻 Developer

**Manav Patel**

MSc. IT Student | Cybersecurity Enthusiast | Full Stack Developer

GitHub: [ManavPatel0309](https://github.com/ManavPatel0309)

## 🎓 Internship

**CodeAlpha Cyber Security Internship**

Task 4 – Network Intrusion Detection System

---

*ITACHI NIDS – Monitor. Detect. Investigate.*
