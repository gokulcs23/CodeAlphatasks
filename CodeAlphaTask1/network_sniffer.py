from scapy.all import sniff, IP, TCP, UDP, Raw

def packet_analyzer(packet):
    if IP in packet:
        src_ip = packet[IP].src
        dst_ip = packet[IP].dst
        protocol = packet[IP].proto

        print("\n==============================")
        print(f"Source IP      : {src_ip}")
        print(f"Destination IP : {dst_ip}")
        print(f"Protocol       : {protocol}")

        if packet.haslayer(TCP):
            print("Layer          : TCP")
        elif packet.haslayer(UDP):
            print("Layer          : UDP")

        if packet.haslayer(Raw):
            print(f"Payload        : {packet[Raw].load}")

print("Starting Network Sniffer...")
print("Press CTRL+C to stop\n")

sniff(prn=packet_analyzer, store=False)
