import time

PROTO_MAP = {6: "TCP", 17: "UDP", 1: "ICMP"}


def _safe_get_layer_attr(pkt, layer_idx, attr):
    try:
        return getattr(pkt[layer_idx], attr)
    except Exception:
        return None


def parse_packet(packet):
    """Return a dict with enriched metadata from a scapy packet object.

    If parsing fails, return None.
    """
    # If caller already passed a dict (demo/testing), normalize and return
    if isinstance(packet, dict):
        packet.setdefault("timestamp", time.time())
        return packet

    try:
        src = _safe_get_layer_attr(packet, 1, "src")
        dst = _safe_get_layer_attr(packet, 1, "dst")
        sport = _safe_get_layer_attr(packet, 2, "sport") or _safe_get_layer_attr(packet, 1, "sport")
        dport = _safe_get_layer_attr(packet, 2, "dport") or _safe_get_layer_attr(packet, 1, "dport")

        proto_num = packet.proto if hasattr(packet, "proto") else None
        proto_name = PROTO_MAP.get(proto_num, "OTHER") if proto_num is not None else None

        payload = None
        try:
            raw = bytes(packet)
            if raw:
                payload = raw[:64]
        except Exception:
            payload = None

        # Try to extract TCP flags and window if present
        tcp_flags = None
        tcp_window = None
        try:
            # prefer layer lookup by name if available
            from scapy.layers.inet import TCP
            tcp = packet.getlayer(TCP)
            if tcp is not None:
                tcp_flags = getattr(tcp, "flags", None)
                tcp_window = getattr(tcp, "window", None)
        except Exception:
            tcp_flags = None
            tcp_window = None

        return {
            "timestamp": time.time(),
            "src": src,
            "dst": dst,
            "sport": sport,
            "dport": dport,
            "length": len(packet),
            "proto": proto_num,
            "proto_name": proto_name,
            "payload_preview": payload,
            "tcp_flags": str(tcp_flags) if tcp_flags is not None else None,
            "tcp_window": tcp_window,
        }
    except Exception:
        return None
