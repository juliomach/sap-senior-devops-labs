# LAB 03 — Docker & microservices

## Objetivo

Empacotar microserviços simples (API + worker), com multi-stage builds, non-root, healthchecks e scan de vulnerabilidades.

## Vídeo

- [Docker Tutorial for Beginners – TechWorld with Nana](https://www.youtube.com/watch?v=3c-iBn73dDE)

## Arquitetura do lab

```text
browser/curl → app:8080 (API Python)
                  ↓
               worker (simula "build agent" a processar jobs)
```

## Exercícios

### 1. Correr localmente com Compose

```bash
cd 03-docker
docker compose up --build
curl http://localhost:8080/health
curl http://localhost:8080/jobs
```

- [ ] Confirma `/health` = 200
- [ ] Confirma `/jobs` lista jobs simulados

### 2. Hardening
- [ ] Confirma user non-root no container (`docker exec ... id`)
- [ ] Multi-stage no `app/Dockerfile`
- [ ] Healthcheck no Compose

### 3. Scan

```bash
docker build -t build-monitor-app:lab03 ./app
docker run --rm aquasec/trivy:latest image build-monitor-app:lab03
```

- [ ] Anota HIGH/CRITICAL e o que farias em produção

### 4. Publicar no GHCR (depois do repo no GitHub)

```bash
echo $GITHUB_TOKEN | docker login ghcr.io -u juliomach --password-stdin
docker tag build-monitor-app:lab03 ghcr.io/juliomach/build-monitor-app:lab03
docker push ghcr.io/juliomach/build-monitor-app:lab03
```

## Evidence

- Output `/health`: _______________
- Trivy summary: _______________
- Image no GHCR (opcional): _______________

## Interview questions

1. Why multi-stage builds?
2. Why non-root containers?
3. Difference between CMD and ENTRYPOINT?
4. How do you shrink image attack surface?

## Definition of Done

- [ ] `docker compose up` funciona
- [ ] Non-root verificado
- [ ] Trivy executado e notas escritas abaixo

## Trade-offs

- 
