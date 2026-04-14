import os
from utils.logger import log_event

def block_ip(ip):
    command = f"sudo iptables -A INPUT -s {ip} -j DROP"
    os.system(command)
    log_event(f"Blocked IP: {ip}")