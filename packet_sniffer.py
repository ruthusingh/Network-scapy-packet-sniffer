import scapy.all as scapy

class PacketSniffer:
    def __init__(self):
        self.packets = []

    def start_sniffing(self):
        print('Starting sniffing...')
        scapy.sniff(prn=self.process_packet, store=False)

    def process_packet(self, packet):
        self.packets.append(packet)
        print(packet.summary())

if __name__ == '__main__':
    sniffer = PacketSniffer()
    sniffer.start_sniffing()