from capture.sniffer import start_sniffing
from intent_engine.intent_classifier import classify
from intent_engine.behavior_analyzer import analyze_behavior
from decision.decision_engine import decide
from firewall.blocker import block_ip
from firewall.alert import send_alert
from utils.logger import log_event

def handle_packet(packet):
    intent = classify(packet)
    behavior = analyze_behavior(packet)

    decision = decide(intent, behavior)

    log_event(f"{packet['src']} → {decision} ({intent}, {behavior})")

    if decision == "BLOCK":
        block_ip(packet["src"])
    elif decision == "ALERT":
        send_alert(packet)

if __name__ == "__main__":
    print("🔥 Intent-Aware Firewall Running...")
    start_sniffing(handle_packet)