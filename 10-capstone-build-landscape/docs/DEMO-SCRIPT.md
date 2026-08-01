# Demo script (English, ~6 minutes)

## 1. Context (30s)

"I built a small build-landscape monitor to mirror the SAP JD: observe CI/build health, deploy via GitOps, and alert on failure — all on a free kind cluster."

## 2. Git + CI (60s)

- Show GitHub repo structure
- Open a green Actions run
- Mention tests + image build + Trivy

## 3. GitOps (90s)

- Show Flux controllers
- Change a value via PR / commit
- Show reconcile (`flux get kustomizations`)

## 4. App + metrics (90s)

- `curl /landscape` and `/metrics`
- Grafana dashboard

## 5. Incident drill (90s)

- Break a deploy / crash a pod
- Show alert path + runbook
- Restore via Git

## 6. Close (30s)

"If I joined the team, I'd apply the same patterns to your real build landscape: reliable automation, strong observability, and minimal SPOFs."
