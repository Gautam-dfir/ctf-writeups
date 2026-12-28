from scapy.all import rdpcap, TCP, Raw, IP
pkts = rdpcap("exfil.pcap")
streams = {}
for p in pkts:
    if p.haslayer(TCP) and p.haslayer(Raw) and p[IP].dst == "203.0.113.77":
        streams.setdefault(p[TCP].sport, {})[p[TCP].seq] = bytes(p[Raw].load)
for port in sorted(streams):
    data = b"".join(streams[port][s] for s in sorted(streams[port]))
    print(f"===== port {port} ({len(data)} bytes) =====")
    print(data.decode(errors="replace"))
    open(f"stream_{port}.bin", "wb").write(data)
