# LAB 07 — Flux (GitOps / CD)

## Objetivo

O cluster reconcilia o estado a partir do Git. GitHub Actions **não** faz `kubectl apply` de produção.

## Vídeo

- [Full GitOps Tutorial: Flux CD – Anais Urlichs](https://www.youtube.com/watch?v=5u45lXmhgxA)

## Pré-requisitos

- Repo público ou Flux com credenciais para repo privado
- Cluster kind do Lab 04
- `flux` CLI instalado
- Conta GitHub `juliomach`

## Bootstrap (após publicar o repo)

```bash
# Exporta um PAT com repo permissions (ou usa gh auth)
export GITHUB_TOKEN=...

flux check --pre
flux bootstrap github \
  --owner=juliomach \
  --repository=sap-senior-devops-labs \
  --branch=main \
  --path=07-flux/clusters/kind \
  --personal
```

Isto cria commits de componentes Flux no path indicado.

## Exercícios

1. - [ ] Bootstrap Flux no kind
2. - [ ] Confirma `flux get all`
3. - [ ] Ajusta `07-flux/apps/build-monitor` para apontar ao chart/manifests
4. - [ ] **Drift test:** altera replicas manualmente com kubectl; espera Flux repor o estado do Git
5. - [ ] Documenta o loop GitOps em `07-flux/NOTES.md`

## Modelo mental (Senior)

```text
Developer PR → merge main
    → Actions: test + build + push image (CI)
    → Git manifests/chart values updated (manual or image automation)
    → Flux reconciles cluster (CD)
```

## Evidence

- `flux get kustomizations` output: _______________
- Drift correction observed: _______________

## Interview questions

1. GitOps benefits vs push-based deploy from CI?
2. How do you handle secrets with Flux (Sealed Secrets / SOPS / cloud KMS)?
3. What happens if Flux cannot reach the Git repo?
4. App-of-apps / multi-tenancy patterns?

## Definition of Done

- [ ] Flux installed via bootstrap
- [ ] App reconciliada a partir do Git
- [ ] Drift correction demonstrado
- [ ] NOTES preenchidas

## Cleanup note

`kind delete cluster --name sap-devops` remove o cluster; o Git continua a ser a fonte de verdade.
