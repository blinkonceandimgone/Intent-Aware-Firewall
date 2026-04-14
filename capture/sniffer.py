from scapy.all import sniff, conf, AsyncSniffer
from capture.parser import parse_packet

# Module-level reference to the running sniffer so it can be stopped
_current_sniffer = None


def start_sniffing(callback, timeout=None, count=0, iface=None):
    """Start packet capture and call `callback(parsed_packet)` for each.

    Uses `AsyncSniffer` when available so captures can be stopped later via
    `stop_sniffing()`. Maintains compatibility by blocking until complete
    when called synchronously.

    Parameters:
    - callback: function(parsed_dict)
    - timeout: seconds to run (None = run forever)
    - count: max number of packets to capture (0 = unlimited)
    - iface: interface name or None
    """
    global _current_sniffer

    def process(packet):
        parsed = parse_packet(packet)
        if parsed:
            callback(parsed)

    try:
        # Try L2/normal sniff first
        sniffer = AsyncSniffer(prn=process, store=False, timeout=timeout, count=count, iface=iface)
        _current_sniffer = sniffer
        sniffer.start()
        # Block the caller until sniffer finishes when called synchronously
        sniffer.join()
    except Exception:
        # Fallback to layer-3 socket when libpcap/winpcap is not available
        try:
            sniffer = AsyncSniffer(prn=process, store=False, timeout=timeout, count=count, iface=iface, L3socket=conf.L3socket)
            _current_sniffer = sniffer
            sniffer.start()
            sniffer.join()
        except Exception:
            # Last resort: use blocking sniff (older behavior)
            sniff(prn=process, store=False, timeout=timeout, count=count, iface=iface)


def stop_sniffing():
    """Stop a running AsyncSniffer if present."""
    global _current_sniffer
    if _current_sniffer is None:
        return False
    try:
        _current_sniffer.stop()
        _current_sniffer = None
        return True
    except Exception:
        return False