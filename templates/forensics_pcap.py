#!/usr/bin/env python3
"""Шаблон разбора PCAP/PCAPNG файлов через Scapy (DNS, HTTP/TCP, поиск флага)."""

import re
import sys

try:
    from scapy.all import DNS, DNSQR, Raw, TCP, rdpcap
except ImportError:
    print("Установи библиотеку: pip install scapy")
    sys.exit(1)

FLAG_RE = re.compile(rb"(?:flag|ctf)\{[^}\r\n]+\}", re.IGNORECASE)


def inspect_pcap(path: str) -> None:
    """Читает PCAP, собирает DNS-запросы и Raw TCP-нагрузку."""
    packets = rdpcap(path)
    print(f"[*] Загружено пакетов: {len(packets)}")

    dns_queries: list[str] = []
    tcp_payloads: list[bytes] = []

    for pkt in packets:
        if pkt.haslayer(DNS) and pkt.haslayer(DNSQR) and pkt[DNS].qr == 0:
            qname = pkt[DNSQR].qname.decode(errors="replace").rstrip(".")
            dns_queries.append(qname)

        if pkt.haslayer(TCP) and pkt.haslayer(Raw):
            payload = bytes(pkt[Raw].load)
            tcp_payloads.append(payload)
            if match := FLAG_RE.search(payload):
                print(f"[+] Флаг в TCP Raw: {match.group(0)!r}")

    if dns_queries:
        print(f"[*] Уникальных DNS-запросов: {len(set(dns_queries))}")
        for q in dns_queries[:15]:
            print("   DNS:", q)

    combined = b"".join(tcp_payloads)
    if match := FLAG_RE.search(combined):
        print(f"[+] Флаг в склеенном потоке: {match.group(0)!r}")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Использование: python forensics_pcap.py <capture.pcapng>")
        sys.exit(0)
    inspect_pcap(sys.argv[1])
