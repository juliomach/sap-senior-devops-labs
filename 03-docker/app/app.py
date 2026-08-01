from http.server import BaseHTTPRequestHandler, HTTPServer
import json
import os
import urllib.request

WORKER_URL = os.environ.get("WORKER_URL", "http://worker:8081")


class Handler(BaseHTTPRequestHandler):
    def _json(self, code: int, payload: dict) -> None:
        body = json.dumps(payload).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self) -> None:  # noqa: N802
        if self.path == "/health":
            self._json(200, {"status": "ok", "service": "app"})
            return
        if self.path == "/jobs":
            try:
                with urllib.request.urlopen(f"{WORKER_URL}/jobs", timeout=3) as resp:
                    data = json.loads(resp.read().decode())
                self._json(200, data)
            except Exception as exc:  # noqa: BLE001 — lab demo
                self._json(503, {"error": str(exc)})
            return
        self._json(404, {"error": "not found"})

    def log_message(self, fmt: str, *args) -> None:  # quieter logs
        return


if __name__ == "__main__":
    HTTPServer(("0.0.0.0", 8080), Handler).serve_forever()
