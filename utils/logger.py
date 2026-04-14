import logging
import os
from config import LOG_FILE
import json
from config import LOG_JSON

os.makedirs(os.path.dirname(LOG_FILE), exist_ok=True)
os.makedirs(os.path.dirname(LOG_JSON), exist_ok=True)

logging.basicConfig(
    filename=LOG_FILE,
    level=logging.INFO,
    format="%(asctime)s - %(message)s"
)

def log_event(message):
    logging.info(message)
    try:
        print(message)
    except UnicodeEncodeError:
        # Fallback for consoles that can't print certain unicode characters
        safe = message.encode("ascii", errors="replace").decode("ascii")
        print(safe)


def log_json_event(event: dict):
    """Append a JSON line to the configured JSON log and also log a summary."""
    try:
        with open(LOG_JSON, "a", encoding="utf-8") as f:
            f.write(json.dumps(event, ensure_ascii=False) + "\n")
    except Exception:
        # If JSON logging fails, still print a fallback
        log_event(f"[json-log-failed] {event}")