from flask import Flask, render_template, Response, jsonify
import json
import sys
import os

# Ensure project root is on sys.path so imports like `from config import ...` work
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
import time
import os
import threading
from config import LOG_JSON
from capture.decision.firewall import main as fw
from capture.sniffer import start_sniffing

app = Flask(__name__, static_folder="static", template_folder="templates")

# Background sniffer thread handle
sniffer_thread = None

def start_sniffer_thread(timeout=None, iface=None):
    global sniffer_thread
    if sniffer_thread and sniffer_thread.is_alive():
        return

    def runner():
        try:
            # start_sniffing will fallback to L3 socket when needed
            start_sniffing(fw.handle_packet, timeout=timeout, iface=iface)
        except Exception as e:
            print("Sniffer error:", e)

    sniffer_thread = threading.Thread(target=runner, daemon=True)
    sniffer_thread.start()



@app.route("/")
def index():
    return render_template("index.html")


def event_stream():
    # Ensure file exists
    if not os.path.exists(LOG_JSON):
        open(LOG_JSON, "a").close()

    with open(LOG_JSON, "r", encoding="utf-8") as f:
        # seek to end, but allow replay of last N lines by changing logic
        f.seek(0, os.SEEK_END)
        while True:
            line = f.readline()
            if not line:
                time.sleep(0.5)
                continue
            line = line.strip()
            if not line:
                continue
            # SSE 'data:' frame
            yield f"data: {line}\n\n"


@app.route("/stream")
def stream():
    return Response(event_stream(), mimetype="text/event-stream")


@app.route('/sniffer/start')
def sniffer_start():
    start_sniffer_thread()
    return jsonify({"status": "started"})


@app.route('/sniffer/stop')
def sniffer_stop():
    # Attempt to stop the sniffer gracefully
    try:
        from capture.sniffer import stop_sniffing
        stopped = stop_sniffing()
    except Exception as e:
        print('stop error', e)
        stopped = False

    return jsonify({"stopped": bool(stopped)})


@app.route('/sniffer/status')
def sniffer_status():
    running = sniffer_thread is not None and sniffer_thread.is_alive()
    return jsonify({"running": running})


@app.route('/summary')
def summary():
    counts = {"total": 0, "allowed": 0, "blocked": 0, "suspicious": 0, "unknown": 0}
    try:
        if not os.path.exists(LOG_JSON):
            return jsonify(counts)
        with open(LOG_JSON, "r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                try:
                    obj = json.loads(line)
                except Exception:
                    continue
                counts["total"] += 1
                d = (obj.get("decision") or "").lower()
                if d in counts:
                    counts[d] += 1
                else:
                    counts["unknown"] += 1
    except Exception as e:
        print("summary error:", e)
    return jsonify(counts)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False, threaded=True)
