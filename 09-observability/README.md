# LAB 09 — Observability (Prometheus, Grafana, Loki + enterprise awareness)

## Objetivo

Montar a stack OSS alinhada com o background do Jordan (Prometheus/Grafana) e preparar respostas sobre Splunk/Dynatrace.

## Vídeos

- [Prometheus Monitoring – TechWorld with Nana](https://www.youtube.com/watch?v=h4Sl21ANiRk)
- Loki: pesquisa “Grafana Loki tutorial” (canal Grafana)
- Dynatrace overview + Splunk fundamentals (awareness)

## Parte A — kube-prometheus-stack (kind)

```bash
helm repo add prometheus-community https://prometheus-community.github.io/charts
helm repo update

helm upgrade --install monitor prometheus-community/kube-prometheus-stack \
  -n monitoring --create-namespace \
  -f 09-observability/prometheus/values-kind.yaml

kubectl -n monitoring get pods
kubectl -n monitoring port-forward svc/monitor-grafana 3000:80
# user: admin  / password: ver values (lab-password)
```

### Exercícios Prometheus/Grafana
- [ ] Abre Grafana e explora dashboards Kubernetes
- [ ] Cria dashboard “Build Landscape” (mesmo que manual) com:
  - pods unhealthy
  - restarts
  - (mais tarde) métricas da app
- [ ] Cria 1 alerta (ex.: `KubePodCrashLooping`) e escreve runbook em `09-observability/grafana/RUNBOOK.md`

## Parte B — Loki

```bash
helm repo add grafana https://grafana.github.io/helm-charts
helm upgrade --install loki grafana/loki-stack \
  -n monitoring \
  -f 09-observability/loki/values-kind.yaml
```

- [ ] Configura datasource Loki no Grafana (se o chart não criar)
- [ ] Pesquisa logs do namespace `build-landscape`
- [ ] Documenta correlação métricas ↔ logs

## Parte C — Splunk & Dynatrace (awareness, sem custo enterprise)

Lê e preenche `09-observability/enterprise-awareness/NOTES.md`:

- Quando uma empresa escolhe Dynatrace vs Prometheus stack
- Agentes / OneAgent vs exporters
- Splunk: ingestão, indexes, alertas — papel em security/ops
- Como falarias disso na SAP (compliance, supportability, existing enterprise contracts)

Opcional: trial gratuito Dynatrace ou Splunk se quiseres 1 dashboard real — **não é obrigatório**.

## Evidence

- Screenshot Grafana: `09-observability/grafana/evidence/` (cria pasta)
- Runbook preenchido
- Enterprise notes preenchidas

## Interview questions

1. RED vs USE metrics — examples for a build system?
2. How do you avoid alert fatigue?
3. Logs vs metrics vs traces — when each?
4. Prometheus pull vs Dynatrace agent model?

## Definition of Done

- [ ] Prometheus + Grafana no kind
- [ ] Loki a recolher logs (ou tentativa documentada)
- [ ] 1 runbook
- [ ] Enterprise awareness notes
