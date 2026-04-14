from utils.logger import log_event

def send_alert(packet):
    log_event(f"ALERT: Suspicious traffic from {packet.get('src')}")
