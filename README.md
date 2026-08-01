# SAP Senior DevOps Labs

Monorepo de preparação para a posição **Senior DevOps Engineer** na SAP (equipa do Jordan Dickson).

Foco: **Bash**, **Python**, **Git**, **GitHub Actions**, **Docker**, **Kubernetes**, **Helm**, **Flux**, **Prometheus / Grafana / Loki**, com overview de Splunk e Dynatrace.

Ambiente alvo: **100% gratuito** — Docker Desktop + [kind](https://kind.sigs.k8s.io/) (Kubernetes local).

GitHub: [juliomach](https://github.com/juliomach)

---

## Porquê este plano

O job description e o percurso do hiring manager apontam para:

- Monitorização de um **build landscape**
- **GitOps** (Flux) + CI (GitHub Actions)
- **Helm / Kubernetes** com qualidade de produção
- Stack de observabilidade (**Prometheus / Grafana**)
- Automação com mindset cloud (aqui: Bash + Python)
- Redução de **SPOFs** e exposição a vulnerabilidades

---

## Estrutura

| Pasta | Lab | Tech |
|-------|-----|------|
| [00-roadmap](./00-roadmap) | Mapa e ordem de estudo | — |
| [01-git](./01-git) | Git workflow sénior | Git |
| [02-automation-bash-python](./02-automation-bash-python) | Automação operacional | Bash, Python |
| [03-docker](./03-docker) | Containers & microserviços | Docker |
| [04-kubernetes](./04-kubernetes) | Orquestração local (kind) | Kubernetes |
| [05-helm](./05-helm) | Packaging | Helm |
| [06-github-actions](./06-github-actions) | Continuous Integration | GitHub Actions |
| [07-flux](./07-flux) | Continuous Delivery / GitOps | Flux |
| [08-cloud-managed](./08-cloud-managed) | Conceitos managed K8s + DB (sem custo) | Cloud mindset |
| [09-observability](./09-observability) | Métricas, logs, dashboards | Prometheus, Grafana, Loki (+ Splunk/Dynatrace) |
| [10-capstone-build-landscape](./10-capstone-build-landscape) | Projeto portfolio | Tudo integrado |

---

## Pré-requisitos (Windows)

1. [Docker Desktop](https://www.docker.com/products/docker-desktop/) (WSL2 backend recomendado)
2. [kind](https://kind.sigs.k8s.io/docs/user/quick-start/#installation)
3. [kubectl](https://kubernetes.io/docs/tasks/tools/)
4. [Helm](https://helm.sh/docs/intro/install/)
5. [Flux CLI](https://fluxcd.io/flux/installation/)
6. Git + Python 3.11+ + Git Bash ou WSL para scripts `.sh`

Script de verificação:

```bash
./scripts/check-prereqs.sh
```

---

## Como usar

1. Lê [00-roadmap/README.md](./00-roadmap/README.md)
2. Segue os labs **na ordem** (cada um assume o anterior)
3. Assiste o vídeo indicado **antes** de cada lab
4. Completa a checklist e preenche a secção **Evidence** do README do lab
5. No final, o Lab 10 é o artefacto para mostrar na entrevista

---

## Regra de ouro (nível Senior)

Não basta “fazer funcionar”. Em cada lab documenta:

- **O que** implementaste
- **Porquê** essa escolha (trade-offs)
- **Como** falhas e recuperas (troubleshooting)
- **Que risco** mitigaste (SPOF, security, blast radius)

---

## Licença

Material de estudo pessoal — usa e adapta à vontade.
