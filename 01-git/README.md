# LAB 01 — Git (Senior workflow)

## Objetivo

Demonstrar familiaridade profissional com Git no teu GitHub (`juliomach`): branching, PRs, merges, tags, conflitos e histórico legível.

## Vídeo (antes do lab)

- [Git & GitHub Crash Course – Traversy Media](https://www.youtube.com/watch?v=SWYqp7iY_Tc)

## Contexto Senior

Numa equipa SAP/DevOps, Git não é “guardar ficheiros”: é a fonte de verdade para GitOps (Flux), auditoria e colaboração. O manager deve ver commits claros e PRs com intenção.

## Setup

Este monorepo já é o teu playground. Quando fores publicar:

```bash
# Na raiz do monorepo
git remote add origin https://github.com/juliomach/sap-senior-devops-labs.git
git branch -M main
git push -u origin main
```

(Cria o repo vazio em https://github.com/new primeiro.)

## Exercícios

### 1. Primeiro commit limpo
- [ ] Garante `.gitignore` adequado (já existe na raiz)
- [ ] Commit inicial com mensagem Conventional Commits: `chore: bootstrap sap senior devops labs`

### 2. Feature branch + PR
- [ ] Cria `feature/lab01-git-practice`
- [ ] Edita `01-git/NOTES.md` (cria se não existir) com 5 notas tuas sobre Git
- [ ] `git push -u origin HEAD`
- [ ] Abre Pull Request no GitHub (mesmo self-review)
- [ ] Merge com **squash** (documenta no NOTES porquê squash vs merge commit)

### 3. Hotfix simulado
- [ ] Em `main`, cria `hotfix/typo-readme`
- [ ] Corrige um typo pequeno no README da raiz
- [ ] Tag: `git tag -a v0.1.0 -m "lab01 baseline"`
- [ ] Push da tag: `git push origin v0.1.0`

### 4. Conflito de merge (de propósito)
- [ ] Duas branches alteram a mesma linha em `01-git/NOTES.md`
- [ ] Resolve o conflito, commit `fix: resolve notes merge conflict`
- [ ] Explica no NOTES o que era o conflito e como resolveste

### 5. Rebase vs merge (conceito)
- [ ] Faz um rebase de feature em cima de `main` **numa branch de prática**
- [ ] Escreve em `NOTES.md` quando usarias rebase vs merge em equipa

### 6. Proteção de main (GitHub UI)
- [ ] Em Settings → Branches: require PR before merge (se plano gratuito permitir)
- [ ] Screenshot em `01-git/evidence/` (opcional)

## Deliverables

| Artefacto | Onde |
|-----------|------|
| Histórico de branches/PRs | GitHub |
| Notas + trade-offs | `01-git/NOTES.md` |
| Tag `v0.1.0` | GitHub Releases/tags |

## Evidence (preenche tu)

- Link do PR: _______________
- Tag: _______________
- O que aprendeste de novo: _______________

## Perguntas de entrevista (prática em inglês)

1. When do you squash merge vs create a merge commit?
2. How do you recover from a bad force-push on a shared branch?
3. What does a good commit message look like for ops changes?
4. How would you structure repos for app code vs GitOps manifests?

## Definition of Done

- [ ] Remoto `origin` aponta para `juliomach/sap-senior-devops-labs`
- [ ] Pelo menos 1 PR merged
- [ ] 1 tag criada
- [ ] `NOTES.md` preenchido
- [ ] Consegues explicar o fluxo em 3 minutos em inglês
