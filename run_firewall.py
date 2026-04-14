import sys
from capture.decision.firewall import main

def main_runner():
    # Ensure project root is on sys.path when executed directly
    if "" not in sys.path:
        sys.path.insert(0, "")
    main.run()

if __name__ == "__main__":
    main_runner()
