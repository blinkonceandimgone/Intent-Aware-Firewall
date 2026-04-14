def extract_features(packet):
    return [
        packet.get("length", 0),
        packet.get("proto", 0)
    ]
