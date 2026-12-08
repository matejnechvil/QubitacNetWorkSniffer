import packet_parser

all_flows = {}

def parse_flows(packets):

    all_flows = {}

    for packet in packets:

        endpoint_a = (packet["src_ip"], packet["src_port"])
        endpoint_b = (packet["dst_ip"], packet["dst_port"])

        endpoints = tuple(sorted(
            [endpoint_a, endpoint_b],
            key=lambda endpoint: (endpoint[0], endpoint[1] or 0)
        ))

        flow_key = (endpoints, packet["protocol"])

        if flow_key not in all_flows:
            all_flows[flow_key] = {
                "src_ip": endpoints[0][0],
                "dst_ip": endpoints[1][0],
                "src_port": endpoints[0][1],
                "dst_port": endpoints[1][1],
                "protocol": packet["protocol"],
                "packets_count": 0,
                "bytes_count": 0,
                "start_time": packet.get("timestamp"),
                "end_time": packet.get("timestamp")
            }

        flow = all_flows[flow_key]

        flow["packets_count"] += 1
        flow["bytes_count"] += packet["size"]
        flow["end_time"] = packet.get("timestamp")

    return list(all_flows.values())
