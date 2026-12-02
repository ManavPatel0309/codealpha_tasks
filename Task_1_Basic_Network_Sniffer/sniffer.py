
from scapy.all import sniff, IP, TCP, UDP, ICMP, Raw
from datetime import datetime
from pathlib import Path
import argparse

LOG_FILE = Path("packet_analysis.txt")
packet_count = 0

protocol_stats = {
    "TCP": 0,
    "UDP": 0,
    "ICMP": 0,
    "OTHER": 0
}


def get_protocol(packet):
    if TCP in packet:
        return "TCP"
    elif UDP in packet:
        return "UDP"
    elif ICMP in packet:
        return "ICMP"
    return "OTHER"


def safe_payload_preview(packet, limit=32):
    """Return a limited hexadecimal payload preview."""
    if Raw in packet:
        payload = bytes(packet[Raw].load)
        return payload[:limit].hex(" ")
    return "No application payload"


def analyze_packet(packet):
    global packet_count

    if IP not in packet:
        return

    packet_count += 1

    source_ip = packet[IP].src
    destination_ip = packet[IP].dst
    protocol = get_protocol(packet)

    protocol_stats[protocol] += 1

    packet_size = len(packet)

    source_port = "-"
    destination_port = "-"

    if TCP in packet:
        source_port = packet[TCP].sport
        destination_port = packet[TCP].dport
    elif UDP in packet:
        source_port = packet[UDP].sport
        destination_port = packet[UDP].dport

    payload = safe_payload_preview(packet)

    report = (
        f"\n{'=' * 55}\n"
        f"Packet Number: {packet_count}\n"
        f"Time: {datetime.now().isoformat(timespec='seconds')}\n"
        f"Source IP: {source_ip}\n"
        f"Destination IP: {destination_ip}\n"
        f"Protocol: {protocol}\n"
        f"Source Port: {source_port}\n"
        f"Destination Port: {destination_port}\n"
        f"Packet Size: {packet_size} bytes\n"
        f"Payload Preview (hex): {payload}\n"
    )

    print(report)

    with LOG_FILE.open("a", encoding="utf-8") as file:
        file.write(report)


def main():
    parser = argparse.ArgumentParser(
        description="Basic Network Sniffer - CodeAlpha Task 1"
    )

    parser.add_argument(
        "-i", "--interface",
        default="eth0",
        help="Network interface (default: eth0)"
    )

    parser.add_argument(
        "-c", "--count",
        type=int,
        default=20,
        help="Number of packets to capture (default: 20)"
    )

    args = parser.parse_args()

    if args.count <= 0:
        parser.error("Packet count must be greater than zero.")

    LOG_FILE.write_text(
        "CodeAlpha Basic Network Sniffer - Packet Analysis\n",
        encoding="utf-8"
    )

    print("==========================================")
    print("     CODEALPHA NETWORK SNIFFER")
    print("==========================================")
    print(f"Interface: {args.interface}")
    print(f"Packet limit: {args.count}")
    print(f"Log file: {LOG_FILE.resolve()}")
    print("Starting packet capture...")
    print("Press Ctrl+C to stop early.\n")

    try:
        sniff(
            iface=args.interface,
            filter="ip",
            prn=analyze_packet,
            count=args.count,
            store=False
        )
    except KeyboardInterrupt:
        print("\nCapture stopped by user.")
    except PermissionError:
        print("\nPermission denied. Run the program with sudo.")
        return
    except OSError as error:
        print(f"\nCapture error: {error}")
        return

    print(f"\nCapture finished. Packets analyzed: {packet_count}")
    print(f"Analysis saved to: {LOG_FILE.resolve()}")

    print("\nProtocol Statistics:")
    for protocol, total in protocol_stats.items():
        print(f"{protocol}: {total}")


if __name__ == "__main__":
    main()
