# Working on SismoDelta

[Português (Brasil)](docs/pt-BR/AGENTS.md)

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
2. English is canonical. Update the corresponding file under `docs/pt-BR/` when public instructions or project decisions change. Keep CLI messages in both languages and preserve the language-neutral JSON contract.
3. Run `python -m unittest discover -s tests -v` and `git diff --check`. Reproduce affected CLI commands from the README. Review staged contents for local material.
4. Version all ten foundation documents and their Portuguese counterparts. Store private notes in `local/`. Keep the interview script, SQLite databases, and secrets out of Git.
5. Update the changelog for visible changes and the plan for meaningful handoffs. Record exact commands, evidence, blockers, and the next action. Distinguish local results from remote CI.

## Delegation

When authorized, split USGS contract research, regression cases, and documentation review into independent tasks. Give each task a requirement, change boundaries, and expected evidence. The integrator verifies the combined result and handles publication. See [task templates](PROMPTS.md).
