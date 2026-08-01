#!/usr/bin/env bash
# LAB 02 — HTTP healthcheck with retries (Senior-style Bash)
#
# Usage:
#   ./healthcheck.sh <url> [url...]
#   ./healthcheck.sh --timeout 5 https://example.com
#
set -euo pipefail

TIMEOUT=5
MAX_RETRIES=3
BASE_SLEEP=1

usage() {
  cat <<'EOF'
Usage: healthcheck.sh [--timeout SECONDS] <url> [url...]
  Checks each URL with curl. Retries with exponential backoff.
  Exit 0 if all URLs eventually succeed; 1 otherwise.
EOF
}

TARGETS=()
while [[ $# -gt 0 ]]; do
  case "$1" in
    --timeout)
      TIMEOUT="${2:?}"
      shift 2
      ;;
    -h|--help)
      usage
      exit 0
      ;;
    --*)
      echo "Unknown flag: $1" >&2
      usage >&2
      exit 2
      ;;
    *)
      TARGETS+=("$1")
      shift
      ;;
  esac
done

if [[ ${#TARGETS[@]} -eq 0 ]]; then
  usage >&2
  exit 2
fi

check_one() {
  local url="$1"
  local attempt=1
  local sleep_for="${BASE_SLEEP}"

  while (( attempt <= MAX_RETRIES )); do
    # TODO (optional): add --json mode that prints structured results
    if curl -fsS --max-time "${TIMEOUT}" -o /dev/null "${url}"; then
      echo "OK  ${url} (attempt ${attempt})"
      return 0
    fi
    echo "RETRY ${url} (attempt ${attempt}/${MAX_RETRIES})" >&2
    sleep "${sleep_for}"
    sleep_for=$(( sleep_for * 2 ))
    attempt=$(( attempt + 1 ))
  done

  echo "FAIL ${url} after ${MAX_RETRIES} attempts" >&2
  return 1
}

overall=0
for url in "${TARGETS[@]}"; do
  if ! check_one "${url}"; then
    overall=1
  fi
done

exit "${overall}"
