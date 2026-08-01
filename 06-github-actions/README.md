# LAB 06 — GitHub Actions (CI)

## Objetivo

Pipeline de CI sénior: lint, testes, build Docker, scan, publish GHCR. **CI não faz deploy no cluster** — isso fica para Flux (Lab 07).

## Vídeo

- [GitHub Actions Tutorial – TechWorld with Nana](https://www.youtube.com/watch?v=R8_veQiYBjI)

## Onde está o workflow

No monorepo, o workflow real vive em:

```text
.github/workflows/ci.yml
```

(A pasta `06-github-actions/` documenta o lab; o ficheiro ativo está na raiz para o GitHub o detetar.)

## Exercícios

1. Publica o monorepo em `juliomach/sap-senior-devops-labs`
2. Abre Actions no GitHub e confirma o workflow a correr no push/PR
3. Extensões Senior (escolhe ≥2):
   - [ ] Cache de pip
   - [ ] Job `shellcheck` nos scripts Bash
   - [ ] Trivy fail on CRITICAL
   - [ ] Build matrix (opcional)
   - [ ] Environment protection para publish
4. Garante que o Python report do Lab 02 consegue listar runs deste workflow

## Permissions note

Para push ao GHCR, o `GITHUB_TOKEN` default normalmente basta com:

```yaml
permissions:
  contents: read
  packages: write
```

## Evidence

- Link do run verde: _______________
- Imagem publicada (se aplicável): _______________

## Interview questions

1. How do you keep secrets out of logs?
2. OIDC to cloud vs long-lived keys — why prefer OIDC?
3. Why separate CI (Actions) from CD (Flux)?
4. How do you speed up pipelines without hiding failures?

## Definition of Done

- [ ] Workflow verde em `main`
- [ ] Testes Python a correr no CI
- [ ] Notas de melhorias no fim deste README

## Improvements I added

- 
