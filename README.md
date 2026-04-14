# Intent-Aware Firewall (IAF) — Demo

This repository contains a small prototype of an Intent-Aware Firewall.

Quick start (demo mode):

1. (Optional) Create and activate a virtualenv.
2. Install requirements:

```bash
pip install -r requirements.txt
```

3. Run the demo (trains a small model if missing and simulates packets):

```bash
python -u run_demo.py
```

Notes:
- `run_firewall.py` will start live sniffing via `scapy` (requires root/administrator privileges).
- For safe local testing, prefer `run_demo.py` which simulates traffic.
- The project uses a fallback dummy model when `scikit-learn` is not available so tests and demos run without optional heavy dependencies.

Logging:

- Human-readable logs are written to the file configured in `LOG_FILE` (`data/logs/firewall.log`).
- Structured events are also appended as JSON lines to the file configured in `LOG_JSON` (`data/logs/firewall.jsonl`). Each line is a JSON object containing `timestamp`, `src`, `dst`, `sport`, `dport`, `proto`, `length`, `tcp_flags`, `decision`, `intent`, and `behavior`.

This makes it easy to ingest firewall events into downstream processors or SIEMs.

Web UI

- A simple web UI is available under `web/` and streams structured events from the JSONL file using Server-Sent Events (SSE).
- Start it with:

```bash
pip install -r requirements.txt
python -u run_web.py
```

Open http://localhost:5000 in your browser to view live events.
