# Roadmap

| Etapa | Condição para avançar | Evolução prevista |
| --- | --- | --- |
| MVP de portfólio | Demo reproduzível e verificação do remoto. | CLI, SQLite, boletim JSON v1 e testes automatizados. |
| Demo opcional no GitHub Pages | Uma pessoa entende em até 30 segundos o que entrou no feed e o que foi revisado, sem instalar Python. | Uma página bilíngue com resultados sintéticos identificados e gerados pela CLI existente. |
| Uso editorial repetido | Evidência de que alguém precisa comparar boletins com intervalos variáveis ou manter mais de um consumidor. | Avaliar seleção de capturas e separar persistência, comparação e renderização se a CLI continuar sendo a entrada principal. |
| Identidade além do ID preferencial | Exemplos reais de troca de ID causarem entradas falsas em volume relevante. | Testar um protótipo com aliases e conflitos do USGS. Preservar os IDs brutos e a explicação de cada correspondência. |

O [resumo do projeto](PROJECT_BRIEF.md) delimita o escopo atual. Propostas de expansão precisam apontar para uma [meta](GOALS.md) e ganhar critérios em [REQUIREMENTS.md](REQUIREMENTS.md).

## Avaliação do GitHub Pages

Uma página em `mauro0805.github.io/sismodelta/` ajuda quem avalia o portfólio a ver o resultado em um clique. Mostraria o evento novo, os campos revisados com antes e depois e o resultado do reprocessamento. Também teria identificação da amostra sintética, datas das capturas, crédito ao USGS e link para o repositório. O valor está em mostrar a demo. Uma cópia do README acrescentaria pouco.

O Pages hospeda arquivos estáticos. A CLI Python e SQLite pode gerar o JSON antes da publicação, e a página apenas apresenta o resultado. Assim, a comparação fica no código existente e a página funciona sem serviço de banco ou consulta ao feed no navegador. [Visão geral do GitHub Pages](https://docs.github.com/en/pages/getting-started-with-github-pages/what-is-github-pages) · [Hospedagem estática e linguagens](https://docs.github.com/en/pages/getting-started-with-github-pages/creating-a-github-pages-site)
