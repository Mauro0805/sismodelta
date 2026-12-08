# Guia de trabalho do SismoDelta

[English](../../AGENTS.md)

Leia o [resumo](PROJECT_BRIEF.md), os [requisitos](REQUIREMENTS.md) afetados e o [plano atual](PLANS.md) antes de mudar código. Consulte as [decisões](DECISIONS.md) ao propor alterações de identidade, armazenamento ou formatos de saída.

## Responsabilidade dos documentos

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

## Entrega e retomada

1. Associe a tarefa a uma meta e a um requisito. Registre qualquer mudança de escopo no resumo e nas decisões afetadas.
2. Rode `python -m unittest discover -s tests -v`. Quando mudar a CLI, confirme o resultado pelos comandos do README. Inspecione `git diff --check` e os arquivos que serão publicados.
3. Registre alteração visível no changelog. Atualize o plano quando houver marco, pendência ou mudança de prioridade. Cite o comando executado, a evidência e o próximo passo na passagem de contexto. Registre resultados do GitHub separadamente das execuções locais.
4. Mantenha os dez documentos de fundação e suas traduções versionados. A versão canônica fica em inglês na raiz. Atualize a tradução em `docs/pt-BR/` quando instruções públicas ou decisões mudarem. Preserve o JSON independente de idioma.
5. Guarde notas privadas em `local/`. Preserve o roteiro de entrevista, os bancos SQLite e as credenciais em caminhos ignorados. Preserve os dados das amostras com sua proveniência.

## Delegação

Quando houver autorização para delegar, pesquisa do contrato USGS, casos de teste e revisão da documentação podem ser tarefas independentes. Defina arquivos, requisitos e evidência esperada antes de delegar. A pessoa responsável pela integração valida o resultado conjunto e controla a publicação. Os modelos estão em [PROMPTS.md](PROMPTS.md).
