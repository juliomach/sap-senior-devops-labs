# LAB 02 — Bash + Python (automation mindset)

## Objetivo

Escrever automação operacional fiável: exit codes, retries, logging, testes. Linguagens: **Bash** e **Python** (sem Go).

## Vídeos (antes do lab)

- [Bash Scripting Full Course – freeCodeCamp](https://www.youtube.com/watch?v=tK9Oc6AEnR4)
- [Python for DevOps – TechWorld with Nana](https://www.youtube.com/watch?v=f5kdaeEG6pM)

## Estrutura

```text
02-automation-bash-python/
├── bash/healthcheck.sh      # starter — completa o lab
├── python/landscape_report.py
├── python/requirements.txt
└── python/tests/test_landscape_report.py
```

## Parte A — Bash

### Exercícios

1. Abre `bash/healthcheck.sh` e completa os TODOs:
   - [ ] `set -euo pipefail`
   - [ ] Retry com backoff exponencial
   - [ ] Exit `0` se todos os targets OK; `1` se algum falhar
   - [ ] Mensagens para stdout (OK) e stderr (FAIL)
2. Testa:

```bash
# Git Bash / WSL
chmod +x 02-automation-bash-python/bash/healthcheck.sh
./02-automation-bash-python/bash/healthcheck.sh https://example.com https://httpstat.us/503
```

3. Bonus Senior:
   - [ ] Flag `--timeout`
   - [ ] Flag `--json` (output estruturado)
   - [ ] ShellCheck limpo (`shellcheck healthcheck.sh`)

## Parte B — Python

### Exercícios

1. Completa `python/landscape_report.py`:
   - [ ] CLI com `argparse` (`--repo`, `--token` opcional via env `GITHUB_TOKEN`)
   - [ ] Lista últimos workflow runs via GitHub API
   - [ ] Gera relatório Markdown em stdout
   - [ ] Logging com módulo `logging`
2. Corre testes:

```bash
cd 02-automation-bash-python/python
python -m venv .venv
# Windows: .venv\Scripts\activate
source .venv/bin/activate
pip install -r requirements.txt
pytest -q
```

3. Gera relatório real do teu repo (depois de publicar):

```bash
export GITHUB_TOKEN=ghp_xxx   # fine-grained: Actions read
python landscape_report.py --owner juliomach --repo sap-senior-devops-labs
```

## Evidence

- Screenshot/output do healthcheck: _______________
- Output do landscape report: _______________
- Testes a passar: _______________

## Perguntas de entrevista

1. Why is `set -euo pipefail` important in Bash ops scripts?
2. How do you make scripts idempotent?
3. How would you schedule this report (cron, Actions, K8s CronJob)?
4. Secrets in scripts — what never to do?

## Definition of Done

- [ ] `healthcheck.sh` com retry + exit codes corretos
- [ ] `landscape_report.py` funcional
- [ ] `pytest` verde
- [ ] Notas de trade-offs no fim deste README (secção abaixo)

## Trade-offs (preenche)

- Bash vs Python for this use case:
- 
