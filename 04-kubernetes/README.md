# LAB 04 — Kubernetes (kind, gratuito)

## Objetivo

Operar a app do Lab 03 em Kubernetes local com kind: deployments, services, probes, HPA, PDB e troubleshooting.

## Vídeo

- [Kubernetes Crash Course – TechWorld with Nana](https://www.youtube.com/watch?v=s_o8dwzRgf4)

## Setup do cluster

```bash
# Na raiz do monorepo
kind create cluster --name sap-devops --config 04-kubernetes/kind-config.yaml
kubectl cluster-info
```

Carregar imagens locais no kind (sem registry pago):

```bash
docker build -t build-monitor-app:lab04 03-docker/app
docker build -t build-monitor-worker:lab04 03-docker/worker
kind load docker-image build-monitor-app:lab04 --name sap-devops
kind load docker-image build-monitor-worker:lab04 --name sap-devops
```

## Deploy

```bash
kubectl apply -f 04-kubernetes/manifests/
kubectl -n build-landscape get pods,svc
kubectl -n build-landscape port-forward svc/build-monitor-app 8080:8080
curl http://127.0.0.1:8080/health
```

## Exercícios

1. **Probes**
   - [ ] Confirma readiness/liveness nos manifests
   - [ ] Quebra readiness de propósito e observa o Service deixar de enviar tráfego

2. **Replicas / SPOF**
   - [ ] Sobe app para 2 replicas
   - [ ] `kubectl delete pod` numa delas e observa self-healing

3. **PDB**
   - [ ] Explica o que o PodDisruptionBudget protege

4. **HPA** (opcional se metrics-server estiver ok no kind)
   - [ ] Instala metrics-server ou documenta limitação do lab local

5. **Troubleshooting drill**
   - [ ] Força CrashLoopBackOff (imagem errada / comando inválido)
   - [ ] Recolhe: `describe`, `logs`, `events`
   - [ ] Escreve o rumo de diagnóstico em `04-kubernetes/TROUBLESHOOTING.md`

## Evidence

- `kubectl get all -n build-landscape` output: _______________
- Incident drill notes: `TROUBLESHOOTING.md`

## Interview questions

1. Readiness vs liveness vs startup probes?
2. How do you debug CrashLoopBackOff?
3. What is a PDB and when is it useless?
4. ClusterIP vs NodePort vs LoadBalancer vs Ingress?

## Definition of Done

- [ ] Cluster kind a correr
- [ ] App + worker healthy
- [ ] Self-healing demonstrado
- [ ] Troubleshooting notes preenchidas

## Cleanup

```bash
kind delete cluster --name sap-devops
```
