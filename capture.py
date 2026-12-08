
from scapy.all import *
from packet_parser import parse_packet

packets_captured = 0
packets_parsed = 0


def handle_packet(packet, on_packet=None):
    global packets_captured, packets_parsed

    packets_captured += 1

    data = parse_packet(packet)

    if data is not None:
        packets_parsed += 1
        print(f"Packet captured: {data['src_ip']}:{data['src_port']} -> {data['dst_ip']}:{data['dst_port']}, Protocol: {data['protocol']}, Size: {data['size']} bytes")

        if on_packet:
            on_packet(data)


def start_capture(interface=None, packet_filter=None, on_packet=None):

    global sniffer

    try:
        sniffer = AsyncSniffer(
            iface=interface,
            filter=packet_filter,
            prn=lambda packet: handle_packet(packet, on_packet),
            store=False
        )

        sniffer.start()

    except Exception as error:
        print(error)


def stop_capture():
    global sniffer

    if sniffer is not None and sniffer.running:
        sniffer.stop()