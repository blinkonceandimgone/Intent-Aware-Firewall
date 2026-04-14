from collections import defaultdict
import time

request_count = defaultdict(list)

def analyze_behavior(packet):
    ip = packet.get("src")
    now = time.time()

    request_count[ip].append(now)

    # Keep last 1 second
    request_count[ip] = [t for t in request_count[ip] if now - t <= 1]

    if len(request_count[ip]) > 20:
        return "ddos"

    return "normal"
