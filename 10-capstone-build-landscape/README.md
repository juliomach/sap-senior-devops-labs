# LAB 10 — Capstone: Build Landscape Monitor

## Objetivo

Entregar o projeto portfolio que o manager reconhece no JD:

> Develop and maintain a monitoring system that overlooks our build landscape.

## Arquitetura alvo (gratuita / kind)

```text
GitHub (juliomach/sap-senior-devops-labs)
   │
   ├─ GitHub Actions  → test + build + scan (+ push GHCR se configurado)
   │
   └─ Flux            → reconcile manifests to kind
          │
   build-monitor app/worker
          │
   Prometheus + Grafana + Loki → health of builds/workloads
```

## Deliverables

1. **App** em `10-capstone-build-landscape/app` (evolução dos labs 02–03)
2. **Deploy** via Helm e/ou Flux (reutiliza 05/07)
3. **Docs** em `docs/`:
   - `ARCHITECTURE.md` (diagrama + decisões)
   - `DEMO-SCRIPT.md` (5–7 min em inglês)
   - `INCIDENT-DRILL.md` (falha → alerta → fix)
4. Screenshots Grafana em `docs/evidence/`

## Exercícios

### A. Evoluir a app
- [ ] Endpoint `/metrics` (Prometheus text format) com contadores de jobs succeeded/failed/running
- [ ] Endpoint `/landscape` agregando estado (mesmo mock)
- [ ] Health detalhado

### B. Integrar observabilidade
- [ ] ServiceMonitor ou scrape annotation
- [ ] Painel Grafana “Build Landscape Health”
- [ ] 1 alerta + runbook

### C. GitOps path
- [ ] Mudança só via Git (PR) → Flux aplica
- [ ] CI verde no PR

### D. Storytelling Senior
- [ ] Ensaiar `DEMO-SCRIPT.md` em voz alta (inglês)
- [ ] Preparar 3 perguntas difíceis e respostas

## Definition of Done (portfolio-ready)

- [ ] README do capstone com quickstart kind
- [ ] Diagrama + trade-offs
- [ ] Demo script ensaiado
- [ ] Incident drill documentado
- [ ] Link GitHub limpo para partilhar

## Quickstart (quando estiveres pronto)

```bash
kind create cluster --name sap-devops --config 04-kubernetes/kind-config.yaml
docker build -t build-monitor-app:lab04 03-docker/app
docker build -t build-monitor-worker:lab04 03-docker/worker
kind load docker-image build-monitor-app:lab04 --name sap-devops
kind load docker-image build-monitor-worker:lab04 --name sap-devops
helm upgrade --install build-monitor 05-helm/charts/build-monitor \
  -n build-landscape --create-namespace \
  -f 05-helm/charts/build-monitor/values-dev.yaml
```

Depois adiciona monitoring (Lab 09) e completa a app do capstone.
