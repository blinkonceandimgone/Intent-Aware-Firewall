"""Small demo runner: ensures a model exists, then simulates packets through the firewall logic."""
from capture.features.models.train_model import train_and_save
from capture.decision.firewall.main import handle_packet
from capture.models.predict import predict
from config import MODEL_PATH
import os

def ensure_model():
    if not os.path.exists(MODEL_PATH):
        print("Model not found — training demo model...")
        train_and_save()

def simulate_packets():
    samples = [
        {"src": "10.0.0.1", "dst": "10.0.0.2", "length": 60, "proto": 6},
        {"src": "10.0.0.3", "dst": "10.0.0.4", "length": 1600, "proto": 17},
        {"src": "10.0.0.5", "dst": "10.0.0.6", "length": 800, "proto": 17},
    ]

    for pkt in samples:
        print('\n--- Processing sample packet:', pkt)
        handle_packet(pkt)

def main():
    ensure_model()
    simulate_packets()

if __name__ == "__main__":
    main()
import os
import importlib
from config import MODEL_PATH

def ensure_model():
    # Importing the train module will create and save the model when missing
    if not os.path.exists(MODEL_PATH):
        print("Training model (demo)...")
        # module path: capture.features.models.train_model
        train_mod = importlib.import_module("capture.features.models.train_model")
        importlib.reload(train_mod)

def main():
    ensure_model()

    # Simulated packet for demo (does not use live sniffing)
    packet = {"src": "192.0.2.1", "dst": "198.51.100.2", "length": 1500, "proto": 17}

    # Import handler and run once
    from capture.decision.firewall.main import handle_packet
    handle_packet(packet)

if __name__ == "__main__":
    main()
