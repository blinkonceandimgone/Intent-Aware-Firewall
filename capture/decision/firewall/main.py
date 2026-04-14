from capture.sniffer import start_sniffing
from capture.intent_engine.intent_classifier import classify
from capture.intent_engine.behaviour_analyzer import analyze_behavior
from capture.decision.decision_engine import decide
from capture.decision.firewall.blocker import block_ip
from capture.decision.firewall.alert import send_alert
from utils.logger import log_event
import time
from utils.logger import log_json_event


def _format_packet_summary(packet):
    ts = packet.get("timestamp") or time.time()
    src = packet.get("src") or "?"
    dst = packet.get("dst") or "?"
    sport = packet.get("sport")
    dport = packet.get("dport")
    proto = packet.get("proto_name") or packet.get("proto") or "?"
    length = packet.get("length") or "?"

    src_full = f"{src}:{sport}" if sport else f"{src}"
    dst_full = f"{dst}:{dport}" if dport else f"{dst}"

    return f"{time.strftime('%Y-%m-%d %H:%M:%S', time.localtime(ts))} | {src_full} -> {dst_full} | proto={proto} len={length}"


def handle_packet(packet):
    # packet may already be a dict (demo) or a parsed dict from parser
    intent = classify(packet)
    behavior = analyze_behavior(packet)

    decision = decide(intent, behavior)

    # Structured, ASCII-safe summary
    summary = _format_packet_summary(packet)
    details = f"decision={decision} intent={intent} behavior={behavior}"
    log_event(f"{summary} | {details}")

    # Emit structured JSON event for downstream processing
    event = {
        "timestamp": packet.get("timestamp") or time.time(),
        "src": packet.get("src"),
        "dst": packet.get("dst"),
        "sport": packet.get("sport"),
        "dport": packet.get("dport"),
        "proto": packet.get("proto_name") or packet.get("proto"),
        "length": packet.get("length"),
        "tcp_flags": packet.get("tcp_flags"),
        "decision": decision,
        "intent": intent,
        "behavior": behavior,
    }
    try:
        log_json_event(event)
    except Exception:
        # Non-fatal — already logged human-readable
        pass

    if decision == "BLOCK":
        block_ip(packet.get("src"))
    elif decision == "ALERT":
        send_alert(packet)


def run():
    print("Intent-Aware Firewall Running...")
    start_sniffing(handle_packet)


if __name__ == "__main__":
    run()
