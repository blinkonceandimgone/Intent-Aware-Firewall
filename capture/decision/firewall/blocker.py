import os
from utils.logger import log_event
from config import BLOCK_DURATION

BLOCKED_FILE = "data/blocked_ips.txt"

def block_ip(ip):
    # Safer cross-platform blocker: record blocked IPs and log.
    os.makedirs(os.path.dirname(BLOCKED_FILE), exist_ok=True)
    with open(BLOCKED_FILE, "a") as f:
        f.write(f"{ip}\n")

    log_event(f"[SIMULATED BLOCK] IP: {ip} (duration={BLOCK_DURATION}s)")
