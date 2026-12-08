# Working on SismoDelta

[Português (Brasil)](#português-brasil)

Read the [brief](PROJECT_BRIEF.md), the relevant [requirements](REQUIREMENTS.md), and the [plan](PLANS.md) before changing code. Check the [decisions](DECISIONS.md) when changing identity, storage, or output contracts.

## Document ownership

| Document | Purpose |
| --- | --- |
| [README.md](README.md) | How to try and use the project. |
| [PROJECT_BRIEF.md](PROJECT_BRIEF.md) | Audience, problem, scope, and architecture. |
| [GOALS.md](GOALS.md) | Measurable outcomes and evidence. |
| [REQUIREMENTS.md](REQUIREMENTS.md) | Expected behavior and acceptance criteria. |
| [DECISIONS.md](DECISIONS.md) | Decisions, rationale, and consequences. |
| [PLANS.md](PLANS.md) | Current work, verification, and handoff. |
| [ROADMAP.md](ROADMAP.md) | Evidence needed before expanding scope. |
| [PROMPTS.md](PROMPTS.md) | Templates for bounded tasks and reviews. |
| [CHANGELOG.md](CHANGELOG.md) | User-facing changes. |

## Delivery and handoff

1. Tie every change to a goal and requirement. Record scope or architecture changes in the relevant document.
2. English is canonical and appears first. Update the Brazilian Portuguese section of the same file when public instructions or project decisions change. Keep CLI messages in both languages and preserve the language-neutral JSON contract.
3. Run `python -m unittest discover -s tests -v` and `git diff --check`. Reproduce affected CLI commands from the README. Run `python site/build.py` when changing the portfolio demo. Review staged contents for local material.
4. Version all ten bilingual foundation documents. Store private notes in `local/`. Keep the interview script, SQLite databases, and secrets out of Git.
5. Update the changelog for visible changes and the plan for meaningful handoffs. Record exact commands, evidence, blockers, and the next action. Distinguish local results from remote CI.

## Delegation

When authorized, split USGS contract research, regression cases, and documentation review into independent tasks. Give each task a requirement, change boundaries, and expected evidence. The integrator verifies the combined result and handles publication. See [task templates](PROMPTS.md).

---

## Português (Brasil)

Leia o [resumo](PROJECT_BRIEF.md), os [requisitos](REQUIREMENTS.md) afetados e o [plano atual](PLANS.md) antes de mudar código. Consulte as [decisões](DECISIONS.md) ao propor alterações de identidade, armazenamento ou formatos de saída.

### Responsabilidade dos documentos

| Documento | Pergunta que responde |
| --- | --- |
| [README.md](README.md) | Como experimentar e usar o projeto? |
| [PROJECT_BRIEF.md](PROJECT_BRIEF.md) | Para quem existe e qual é o escopo? |
| [GOALS.md](GOALS.md) | Como medimos valor e confiabilidade? |
| [REQUIREMENTS.md](REQUIREMENTS.md) | O que precisa funcionar e como aceitar? |
| [DECISIONS.md](DECISIONS.md) | O que decidimos e por quê? |
| [PLANS.md](PLANS.md) | Qual trabalho tem prioridade e onde retomar? |
| [ROADMAP.md](ROADMAP.md) | Que evidência justificaria a próxima etapa? |
| [PROMPTS.md](PROMPTS.md) | Como encomendar e revisar trabalho delimitado? |
| [CHANGELOG.md](CHANGELOG.md) | O que mudou para quem usa o projeto? |

### Entrega e retomada

1. Associe a tarefa a uma meta e a um requisito. Registre qualquer mudança de escopo no resumo e nas decisões afetadas.
2. Rode `python -m unittest discover -s tests -v`. Quando mudar a CLI, confirme o resultado pelos comandos do README. Rode `python site/build.py` quando mudar a demo de portfólio. Inspecione `git diff --check` e os arquivos que serão publicados.
3. Registre alteração visível no changelog. Atualize o plano quando houver marco, pendência ou mudança de prioridade. Cite o comando executado, a evidência e o próximo passo na passagem de contexto. Registre resultados do GitHub separadamente das execuções locais.
4. Mantenha os dez documentos bilíngues versionados. A versão canônica vem primeiro, em inglês. Atualize a seção em português do mesmo arquivo quando instruções públicas ou decisões mudarem. Preserve o JSON independente de idioma.
5. Guarde notas privadas em `local/`. Preserve o roteiro de entrevista, os bancos SQLite e as credenciais em caminhos ignorados. Preserve os dados das amostras com sua proveniência.

### Delegação

Quando houver autorização para delegar, pesquisa do contrato USGS, casos de teste e revisão da documentação podem ser tarefas independentes. Defina arquivos, requisitos e evidência esperada antes de delegar. A pessoa responsável pela integração valida o resultado conjunto e controla a publicação. Os modelos estão em [PROMPTS.md](PROMPTS.md).
