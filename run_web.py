import sys
from web import app

def main_runner():
    if "" not in sys.path:
        sys.path.insert(0, "")
    app.app.run(host="0.0.0.0", port=5000, debug=False, threaded=True)

if __name__ == '__main__':
    main_runner()
