# 00 — Roadmap de aprendizado (Senior DevOps)

## Ordem obrigatória

```text
01 Git
 ↓
02 Bash + Python
 ↓
03 Docker
 ↓
04 Kubernetes (kind)
 ↓
05 Helm
 ↓
06 GitHub Actions (CI)
 ↓
07 Flux (CD / GitOps)
 ↓
08 Cloud managed (conceitos + lab local gratuito)
 ↓
09 Observability (Prom/Grafana/Loki + awareness Splunk/Dynatrace)
 ↓
10 Capstone: Build Landscape Monitor
```

## Estimativa

| Fase | Dias (1–2h/dia) | Fim de semana intensivo |
|------|-----------------|-------------------------|
| 01–02 | 4–5 | 1 |
| 03–05 | 8–10 | 2 |
| 06–07 | 6–8 | 1–2 |
| 08–09 | 6–8 | 1–2 |
| 10 | 5–7 | 1–2 |
| **Total** | **~5–7 semanas** | — |

## Critério “pronto para entrevista” por fase

- **01 Git:** explicas branching, PRs, tags e resolução de conflitos em inglês, com histórico limpo no GitHub.
- **02 Automation:** tens scripts Bash/Python com exit codes, testes e logging — não one-liners.
- **03 Docker:** imagem non-root, multi-stage, healthcheck, scan Trivy.
- **04 K8s:** fazes troubleshooting de CrashLoopBackOff e explicas probes/HPA/PDB.
- **05 Helm:** chart com values por ambiente + `helm template`/`lint`.
- **06 Actions:** pipeline CI que testa, builda, scaneia e publica no GHCR.
- **07 Flux:** drift correction demonstrável; CI não faz `kubectl apply` em prod.
- **08 Cloud:** explicas managed control plane, DB managed, backups e blast radius **sem** precisar de conta paga.
- **09 Obs:** dashboard Grafana + alertas + runbook; sabes posicionar Splunk/Dynatrace vs stack OSS.
- **10 Capstone:** um README com diagrama, screenshots e incident drill.

## Alinhamento com o manager (Jordan Dickson)

Prioriza demonstrar no portfolio:

1. Helm charts bem mantidos
2. Prometheus + Grafana com alertas úteis
3. CI/CD fiável (Actions + Flux)
4. Pensamento de disponibilidade / compliance (ISO/SOC2 awareness)
5. Automação Python/Bash para reduzir toil

## Vídeos — índice rápido

| Lab | Vídeo |
|-----|-------|
| 01 | https://www.youtube.com/watch?v=SWYqp7iY_Tc |
| 02 Bash | https://www.youtube.com/watch?v=tK9Oc6AEnR4 |
| 02 Python DevOps | https://www.youtube.com/watch?v=f5kdaeEG6pM |
| 03 Docker | https://www.youtube.com/watch?v=3c-iBn73dDE |
| 04 Kubernetes | https://www.youtube.com/watch?v=s_o8dwzRgf4 |
| 05 Helm | https://www.youtube.com/watch?v=fy8SHvKi4hI |
| 06 GitHub Actions | https://www.youtube.com/watch?v=R8_veQiYBjI |
| 07 Flux | https://www.youtube.com/watch?v=5u45lXmhgxA |
| 09 Prometheus | https://www.youtube.com/watch?v=h4Sl21ANiRk |

Detalhes e exercícios estão em cada pasta `0X-*/README.md`.
