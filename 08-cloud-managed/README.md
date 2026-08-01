# LAB 08 — Managed Kubernetes + Managed Database (free / concepts)

## Objetivo

Ganhar o **cloud mindset** do JD sem gastar dinheiro: mapear o que fizeste em kind para EKS/GKE/AKS + Postgres managed.

## Porquê kind ainda conta

Em entrevista sénior, o que importa é:

- Saber o que o cloud provider gere vs o que tu geres
- SPOF, backups, networking, IAM, custo, blast radius
- Saber migrar workloads containerizados para managed K8s

## Exercícios (sem conta paga)

### 1. Tabela de responsabilidade

Preenche `08-cloud-managed/RACI-CLOUD.md`:

| Concern | kind (lab) | EKS/GKE/AKS | Who owns failure? |
|---------|------------|-------------|-------------------|
| Control plane | tu (kind) | provider | |
| Worker nodes | docker/kind nodes | managed node groups / autopilot | |
| etcd backups | N/A / ephemeral | provider | |
| Ingress / LB | NodePort | Cloud LB | |
| Cluster upgrades | recreate kind | provider + your surge plan | |

### 2. Managed database (simulado local)

Sobe Postgres local só para modelar o padrão:

```bash
docker run -d --name lab08-pg -e POSTGRES_PASSWORD=lab -p 5432:5432 postgres:16
```

- [ ] Documenta connection string pattern
- [ ] Documenta secret injection (K8s Secret vs External Secrets)
- [ ] Documenta backup/restore conceptual (PITR no managed)

### 3. Migration narrative (English, 2 min)

Escreve em `MIGRATION-STORY.md` como migrarias o build-monitor de kind → managed K8s + managed Postgres.

### 4. Vídeos / docs (leitura)

- Comparar páginas oficiais: EKS vs GKE Autopilot vs AKS (escolhe 1 para aprofundar)
- Search: “managed kubernetes shared responsibility model”

## Interview questions

1. What do you lose/gain moving from self-managed K8s to managed?
2. How do you design for multi-AZ and avoid SPOFs?
3. How do apps authenticate to a managed DB securely?
4. Blue/green or canary on managed K8s — high level approach?

## Definition of Done

- [ ] RACI preenchido
- [ ] Migration story em inglês
- [ ] Postgres local usado só como analogia (podes apagar depois)

```bash
docker rm -f lab08-pg
```
