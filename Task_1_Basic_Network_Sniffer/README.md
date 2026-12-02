
# CodeAlpha Basic Network Sniffer

## Project Overview
A Python-based network sniffer developed as part of the CodeAlpha Cyber Security Internship.

The application uses Scapy to capture and analyze IPv4 network packets in an authorized lab environment.

## Features
- Capture IPv4 network packets
- Detect TCP, UDP and ICMP protocols
- Display source and destination IP addresses
- Display source and destination ports
- Show packet sizes
- Display limited hexadecimal payload previews
- Save packet analysis to a text file
- Generate protocol statistics
- Configure network interface and packet count through command-line arguments

## Technologies Used
- Python
- Scapy
- Kali Linux
- Wireshark

## Installation
Install Scapy:

```bash
sudo apt install python3-scapy
```

## Usage

Capture 20 packets on eth0:

```bash
sudo python3 sniffer.py --interface eth0 --count 20
```

Capture 5 packets on loopback:

```bash
sudo python3 sniffer.py --interface lo --count 5
```

## Output
Packet information is saved in:

`packet_analysis.txt`

## Testing
The application was tested in a Kali Linux VirtualBox environment using controlled local TCP, UDP and ICMP traffic.

## Security Notice
Use this tool only on systems and networks you own or have explicit authorization to test. Avoid capturing private or sensitive traffic.

## Internship
CodeAlpha Cyber Security Internship — Task 1: Basic Network Sniffer.

