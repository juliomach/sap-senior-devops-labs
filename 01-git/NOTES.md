# Lab 01 — Git notes

> Preenche durante o lab. Isto conta como evidência de raciocínio sénior.

## Branching strategy I will use

- **Trunk-Based Development with Short-Lived Feature Branches**:
  - `main` (ou `trunk`) é a única fonte de verdade longa (*production-ready* em todos os momentos).
  - Feature/Fix branches têm vida curta (idealmente < 24–48h) para evitar *merge hell* e desvios de contexto.
  - Nomeação padronizada: `feature/<ticket-id>-desc`, `fix/<ticket-id>-desc`, `hotfix/<ticket-id>-desc`.
  - **Governança**: Push direto na `main` é proibido (*Branch Protection Rules* ativas). Alterações exigem Pull Request (PR), aprovação de revisão de código (mínimo 1 reviewer) e aprovação de todos os checks de CI (linters, testes e verificação de segurança).

## Squash vs merge vs rebase — my rules

- **Squash and Merge (Padrão para Pull Requests de Feature/Fix)**:
  - **Regra**: Todo PR vindo de uma feature branch deve ser fundido via *Squash and Merge* na `main`.
  - **Motivo**: Consolida dezenas de commits intermediários ("wip", "fix typo", "adjust pipeline") em um único commit atômico e limpo na `main`. Mantém o histórico da `main` fácil de ler, reverter (*git revert*) e auditar.
  - **Formato**: O commit resultante deve seguir o padrão *Conventional Commits* (ex: `feat(ci): add sonar scanner step (#12)`).

- **Rebase (Padrão para sincronização local)**:
  - **Regra**: Sempre usar `git rebase main` para atualizar a feature branch antes de abrir/aprovar o PR (`git pull --rebase origin main`).
  - **Motivo**: Garante uma história linear durante o desenvolvimento local e resolve conflitos na branch do desenvolvedor antes de chegar ao repositório central. 
  - **Exceção de segurança**: **Nunca** aplicar `rebase` (ou force push) em branches públicas/compartilhadas (`main`, `release/*`).

- **Merge (Explicit / Non-FF Merge)**:
  - **Regra**: Reservado exclusivamente para a criação de tags de release ou integração de grandes releases de infraestrutura entre branches de ambiente de longo prazo (caso aplicável).
  - **Motivo**: Preserva o nó explicito de mesclagem para auditoria de *compliance* de releases em produção.

## Conflict I resolved

- What conflicted: same section edited in conflict-a and conflict-b
- How I resolved it: kept a combined explanation adn removed conflict markers
- What I would do differently in a team: communicate early / smaller PRs / avoid editing the same lines

## Interview answer draft (English, ~60s)

> "In production GitOps repos I typically..."

