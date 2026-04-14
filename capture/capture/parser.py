def parse_packet(packet):
    try:
        return {
            "src": packet[0][1].src,
            "dst": packet[0][1].dst,
            "length": len(packet),
            "proto": packet.proto if hasattr(packet, 'proto') else 0
        }
    except:
        return None