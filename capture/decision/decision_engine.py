def decide(intent, behavior):
    if intent == "malicious" or behavior == "ddos":
        return "BLOCK"
    elif intent == "suspicious":
        return "ALERT"
    return "ALLOW"
