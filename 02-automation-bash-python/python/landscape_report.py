"""Generate a Markdown report of recent GitHub Actions workflow runs.

Senior DevOps angle: visibility over the "build landscape".
"""

from __future__ import annotations

import argparse
import logging
import os
import sys
from typing import Any

import requests
import truststore

truststore.inject_into_ssl()

LOG = logging.getLogger("landscape_report")
API = "https://api.github.com"


def fetch_workflow_runs(
    owner: str,
    repo: str,
    token: str | None,
    per_page: int = 10,
) -> list[dict[str, Any]]:
    url = f"{API}/repos/{owner}/{repo}/actions/runs"
    headers = {
        "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28",
    }
    if token:
        headers["Authorization"] = f"Bearer {token}"

    resp = requests.get(url, headers=headers, params={"per_page": per_page}, timeout=30)
    resp.raise_for_status()
    payload = resp.json()
    return list(payload.get("workflow_runs", []))


def render_markdown(owner: str, repo: str, runs: list[dict[str, Any]]) -> str:
    lines = [
        f"# Build landscape report — `{owner}/{repo}`",
        "",
        f"Runs fetched: **{len(runs)}**",
        "",
        "| Status | Conclusion | Workflow | Branch | Event | URL |",
        "|--------|------------|----------|--------|-------|-----|",
    ]
    for run in runs:
        lines.append(
            "| {status} | {conclusion} | {name} | {branch} | {event} | [link]({html_url}) |".format(
                status=run.get("status", "-"),
                conclusion=run.get("conclusion") or "-",
                name=run.get("name", "-"),
                branch=run.get("head_branch", "-"),
                event=run.get("event", "-"),
                html_url=run.get("html_url", "#"),
            )
        )
    lines.append("")
    return "\n".join(lines)


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    p = argparse.ArgumentParser(description="GitHub Actions landscape report")
    p.add_argument("--owner", required=True, help="GitHub org/user (e.g. juliomach)")
    p.add_argument("--repo", required=True, help="Repository name")
    p.add_argument("--per-page", type=int, default=10)
    p.add_argument("-v", "--verbose", action="store_true")
    return p.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    logging.basicConfig(
        level=logging.DEBUG if args.verbose else logging.INFO,
        format="%(levelname)s %(message)s",
    )

    token = os.environ.get("GITHUB_TOKEN")
    if not token:
        LOG.warning("GITHUB_TOKEN not set; unauthenticated requests have low rate limits")

    try:
        runs = fetch_workflow_runs(args.owner, args.repo, token, args.per_page)
    except requests.HTTPError as exc:
        LOG.error("GitHub API error: %s", exc)
        return 1

    sys.stdout.write(render_markdown(args.owner, args.repo, runs))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
