"""Small standard-library HTTP API for the job feed."""
import json
import os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

from jobfeed.feed import load, search

DATA_FILE = Path(__file__).resolve().parent.parent / "data" / "jobs.json"


class JobHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        request = urlsplit(self.path)
        if request.path != "/jobs":
            self.send_error(404, "Not found")
            return
        params = parse_qs(request.query)
        city = params.get("city", [None])[0]
        keyword = params.get("q", [None])[0]
        jobs = search(load(DATA_FILE), city=city, role_contains=keyword)
        body = json.dumps(jobs, ensure_ascii=False).encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Access-Control-Allow-Origin", "*")
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, format, *args):
        pass


def main():
    port = int(os.environ.get("PORT", "8000"))
    server = ThreadingHTTPServer(("0.0.0.0", port), JobHandler)
    print(f"Job feed API listening on port {port}")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
