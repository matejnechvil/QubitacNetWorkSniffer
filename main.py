from capture import start_capture, stop_capture
from flows import parse_flows
from database import save_flow, get_flows
import database
from datetime import datetime, timezone
import time


packets = []


def to_dt(ts):
    return datetime.fromtimestamp(ts, tz=timezone.utc) if ts else None

def collect_packet(data):
    packets.append(data)


def main():
    print("Qubitac started")

    # Vytvoření databáze a tabulky
    database.create_database()
    database.init_database()

    # Zachytávání paketů po dobu 5 sekund
    start_capture(on_packet=collect_packet)
    time.sleep(5)
    stop_capture()

    flows = parse_flows(packets)

    for flow in flows:
        save_flow(
            flow["src_ip"],
            flow["dst_ip"],
            flow["src_port"],
            flow["dst_port"],
            flow["protocol"],
            flow["packets_count"],
            flow["bytes_count"],
            to_dt(flow["start_time"]),
            to_dt(flow["end_time"])
        )

    print(f"Captured packets: {len(packets)}")
    print(f"Saved flows: {len(flows)}")

    saved_flows = get_flows()

    print("\n--- DATABASE FLOWS ---")

    for flow in saved_flows:
        print(flow)


main()