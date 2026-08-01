# LAB 05 — Helm

## Objetivo

Empacotar o build-monitor como Helm chart com values por ambiente — alinhado com o background do Jordan (Helm maintainer).

## Vídeo

- [Helm Tutorial – TechWorld with Nana](https://www.youtube.com/watch?v=fy8SHvKi4hI)

## Estrutura

```text
05-helm/charts/build-monitor/
├── Chart.yaml
├── values.yaml
├── values-dev.yaml
├── values-prod.yaml
└── templates/
```

## Exercícios

### 1. Lint + template

```bash
helm lint 05-helm/charts/build-monitor
helm template build-monitor 05-helm/charts/build-monitor -f 05-helm/charts/build-monitor/values-dev.yaml
```

### 2. Install no kind (cluster do Lab 04)

```bash
# Garante imagens carregadas (lab04 tags) ou ajusta values
helm upgrade --install build-monitor 05-helm/charts/build-monitor \
  -n build-landscape --create-namespace \
  -f 05-helm/charts/build-monitor/values-dev.yaml

kubectl -n build-landscape get pods
```

### 3. Diff de ambientes
- [ ] Compara `values-dev.yaml` vs `values-prod.yaml`
- [ ] Explica no `NOTES.md` porque prod tem mais replicas / recursos

### 4. Melhorias Senior (escolhe 2)
- [ ] Adicionar Ingress template (opcional)
- [ ] Adicionar HPA template
- [ ] `helm package` + documentar versionamento semver do chart
- [ ] Helpers em `_helpers.tpl` para labels consistentes

## Evidence

- Output `helm lint`: _______________
- Screenshot/pods healthy: _______________

## Interview questions

1. Helm vs Kustomize — when each?
2. How do you avoid rendering secrets into git via values?
3. What is a chart dependency?
4. How do you test a chart in CI before merge?

## Definition of Done

- [ ] `helm lint` limpo
- [ ] Install no kind OK
- [ ] values-dev/prod documentados
