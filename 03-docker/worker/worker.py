from http.server import BaseHTTPRequestHandler, HTTPServer
import json
import time

# Simulated build landscape jobs
JOBS = [
    {"id": "build-101", "status": "succeeded", "duration_s": 42},
    {"id": "build-102", "status": "running", "duration_s": 15},
    {"id": "build-103", "status": "failed", "duration_s": 8},
]


class Handler(BaseHTTPRequestHandler):
    def _json(self, code: int, payload: dict | list) -> None:
        body = json.dumps(payload).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self) -> None:  # noqa: N802
        if self.path == "/health":
            self._json(200, {"status": "ok", "service": "worker", "ts": int(time.time())})
            return
        if self.path == "/jobs":
            self._json(200, {"jobs": JOBS})
            return
        self._json(404, {"error": "not found"})

    def log_message(self, fmt: str, *args) -> None:
        return


if __name__ == "__main__":
    HTTPServer(("0.0.0.0", 8081), Handler).serve_forever()
