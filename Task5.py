from scapy.all import sniff, IP, TCP, UDP, ICMP

def packet_callback(packet):
    # Check karein ki packet mein IP layer hai ya nahi
    if IP in packet:
        src_ip = packet[IP].src
        dst_ip = packet[IP].dst
        proto = packet[IP].proto
        
        # Protocol ka naam pata karein
        if proto == 6:
            protocol_name = "TCP"
        elif proto == 17:
            protocol_name = "UDP"
        elif proto == 1:
            protocol_name = "ICMP"
        else:
            protocol_name = f"Other ({proto})"

        # Output print karein
        print(f"[+] Packet Captured: {src_ip} -> {dst_ip} | Protocol: {protocol_name}")
        
        # Payload data (agar available ho toh) dikhayein
        if packet.haslayer(TCP) or packet.haslayer(UDP):
            payload = bytes(packet[TCP].payload) if packet.haslayer(TCP) else bytes(packet[UDP].payload)
            if payload:
                print(f"    Payload: {payload[:50]}...") # Pehle 50 bytes dikhayein

print("Starting Network Packet Analyzer...")
print("Press 'Ctrl+C' to stop.")
# sniffer start karein (count=10 matlab 10 packets capture karke ruk jayega)
sniff(prn=packet_callback, count=10, store=False)
