# Architecture — Capstone

## Diagram

```text
[Developer] -> [GitHub PR]
                  |-- CI: GitHub Actions (test/build/scan)
                  |-- CD: Flux reconciles kind cluster
                          |-- build-monitor app/worker
                          |-- Prometheus scrapes /metrics
                          |-- Grafana dashboards + alerts
                          |-- Loki logs
```

## Key decisions

| Decision | Choice | Why |
|----------|--------|-----|
| CI vs CD | Actions + Flux | Auditability; Git as source of truth |
| Local cluster | kind | Zero cost; close enough for interview demos |
| Metrics | Prometheus | Matches JD + hiring manager background |
| Language | Python/Bash | Explicit choice over Go for this prep |

## Non-goals

- Multi-cloud production account
- Full Dynatrace/Splunk enterprise deployment
