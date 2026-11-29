#!/usr/bin/env python3
"""Local dev server for the shower-debate app.

Serves the static files AND exposes POST /api/score, which asks a model to judge a
one-line shower argument and returns {direction, score, comment} as JSON.
The scoring code lives in api/score.py (the same file Vercel runs online).

Backend: Azure OpenAI (gpt-5-mini) on your Azure AI Foundry resource.
Put your key in a file named .env next to this script (see .env.example).

Run:
    python3 server.py
then open http://localhost:8000/
"""

import os
import sys
import threading
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer

HERE = os.path.dirname(os.path.abspath(__file__))


def load_dotenv(path):
    # tiny .env reader (KEY=value per line) so no extra package is needed
    if not os.path.exists(path):
        return
    for line in open(path, encoding="utf-8"):
        line = line.strip()
        if line and not line.startswith("#") and "=" in line:
            key, value = line.split("=", 1)
            os.environ.setdefault(key.strip(), value.strip().strip('"').strip("'"))


load_dotenv(os.path.join(HERE, ".env"))
sys.path.insert(0, HERE)
from api.score import AZURE_ENDPOINT, DEPLOYMENT, handler as ScoreHandler, score_argument  # noqa: E402

PORT = 8000
HOST = "127.0.0.1"


class Handler(SimpleHTTPRequestHandler):
    # same /api/score handling as the deployed function
    do_POST = ScoreHandler.do_POST
    _json = ScoreHandler._json
    log_message = ScoreHandler.log_message

    def do_GET(self):
        if self.path == "/":
            self.path = "/shower-b.html"
        super().do_GET()


def warmup():
    # Azure Standard deployments scale to zero when idle; the first call can take
    # ~30s to wake the model. Fire a throwaway request at boot so the user's first
    # real argument is fast. Runs in a background thread so static serving is instant.
    try:
        print("warming up the model… (first cold call can take ~30s)")
        score_argument("warmup", "AWAY")
        print("model warm ✓")
    except Exception as e:  # noqa: BLE001
        print("warmup skipped:", repr(e))


def main():
    directory = os.path.dirname(os.path.abspath(__file__))
    server = ThreadingHTTPServer((HOST, PORT), partial(Handler, directory=directory))
    print(f"shower-debate server → http://{HOST}:{PORT}/")
    print(f"  backend: Azure OpenAI · {DEPLOYMENT} @ {AZURE_ENDPOINT}")
    threading.Thread(target=warmup, daemon=True).start()
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nbye")
        server.shutdown()


if __name__ == "__main__":
    main()
