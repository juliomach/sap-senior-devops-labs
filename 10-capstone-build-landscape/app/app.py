"""Capstone starter: expose Prometheus metrics for build landscape jobs."""

from __future__ import annotations

from http.server import BaseHTTPRequestHandler, HTTPServer
import json
import os
import urllib.request

WORKER_URL = os.environ.get("WORKER_URL", "http://build-monitor-worker:8081")

# In-memory counters (reset on restart — fine for lab)
REQUESTS = 0


def fetch_jobs() -> dict:
    with urllib.request.urlopen(f"{WORKER_URL}/jobs", timeout=3) as resp:
        return json.loads(resp.read().decode())


def metrics_text(jobs_payload: dict) -> str:
    jobs = jobs_payload.get("jobs", [])
    succeeded = sum(1 for j in jobs if j.get("status") == "succeeded")
    failed = sum(1 for j in jobs if j.get("status") == "failed")
    running = sum(1 for j in jobs if j.get("status") == "running")
    lines = [
        "# HELP build_landscape_jobs Job counts by status",
        "# TYPE build_landscape_jobs gauge",
        f'build_landscape_jobs{{status="succeeded"}} {succeeded}',
        f'build_landscape_jobs{{status="failed"}} {failed}',
        f'build_landscape_jobs{{status="running"}} {running}',
        "# HELP build_landscape_http_requests_total HTTP requests to this service",
        "# TYPE build_landscape_http_requests_total counter",
        f"build_landscape_http_requests_total {REQUESTS}",
        "",
    ]
    return "\n".join(lines)


class Handler(BaseHTTPRequestHandler):
    def _send(self, code: int, body: bytes, content_type: str) -> None:
        self.send_response(code)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self) -> None:  # noqa: N802
        global REQUESTS
        REQUESTS += 1

        if self.path == "/health":
            payload = json.dumps({"status": "ok", "service": "capstone-app"}).encode()
            self._send(200, payload, "application/json")
            return

        if self.path == "/landscape":
            try:
                jobs = fetch_jobs()
                payload = json.dumps({"source": "worker", **jobs}).encode()
                self._send(200, payload, "application/json")
            except Exception as exc:  # noqa: BLE001
                payload = json.dumps({"error": str(exc)}).encode()
                self._send(503, payload, "application/json")
            return

        if self.path == "/metrics":
            try:
                jobs = fetch_jobs()
            except Exception:
                jobs = {"jobs": []}
            body = metrics_text(jobs).encode()
            self._send(200, body, "text/plain; version=0.0.4")
            return

        self._send(404, b'{"error":"not found"}', "application/json")

    def log_message(self, fmt: str, *args) -> None:
        return


if __name__ == "__main__":
    HTTPServer(("0.0.0.0", 8080), Handler).serve_forever()
