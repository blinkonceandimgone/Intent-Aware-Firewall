def extract_features(packet):
    return [
        packet["length"],
        packet["proto"]
    ]