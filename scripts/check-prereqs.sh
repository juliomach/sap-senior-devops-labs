#!/usr/bin/env bash
# Verifica ferramentas necessárias para os labs (kind / gratuito).
set -euo pipefail

ok()   { printf '  [OK]  %s\n' "$1"; }
miss() { printf '  [MISSING] %s\n' "$1"; FAIL=1; }

FAIL=0
echo "Checking prerequisites..."

for bin in git docker kubectl kind helm python3; do
  if command -v "$bin" >/dev/null 2>&1; then
    ok "$bin ($(command -v "$bin"))"
  else
    # Windows Git Bash sometimes has python instead of python3
    if [[ "$bin" == "python3" ]] && command -v python >/dev/null 2>&1; then
      ok "python ($(command -v python))"
    else
      miss "$bin"
    fi
  fi
done

if command -v flux >/dev/null 2>&1; then
  ok "flux"
else
  miss "flux (install before Lab 07)"
fi

if docker info >/dev/null 2>&1; then
  ok "docker daemon reachable"
else
  miss "docker daemon (start Docker Desktop)"
fi

echo
if [[ "${FAIL}" -eq 0 ]]; then
  echo "All critical tools look good. Ready for Lab 01."
  exit 0
else
  echo "Install missing tools, then re-run: ./scripts/check-prereqs.sh"
  exit 1
fi
