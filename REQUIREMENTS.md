# Requirements and acceptance criteria

[Português (Brasil)](#português-brasil)

| Requirement | Acceptance | Goal |
| --- | --- | --- |
| R1. Capture in order | `capture` validates the GeoJSON before creating a new file. `ingest` uses `metadata.generated` and rejects distinct content whose timestamp is equal to or older than the latest import. | G2, G4 |
| R2. Detect changes | The report matches `feature.id` and compares magnitude, depth in kilometers, and review status. It contains only new IDs and tracked revisions. | G1 |
| R3. Retain observations | Absence never deletes history. A returning ID uses its last observation. `null` stays distinct from a known value. | G3 |
| R4. Import idempotently | A byte-identical copy under a different filename is ignored. Snapshots and observations are committed together. Invalid input leaves imported data intact. | G2 |
| R5. Keep output equivalent | English is the default for messages and text reports, with Brazilian Portuguese available. Both render the same comparison. JSON v1 is language-neutral, includes UTC dates and field changes, and distinguishes a baseline from a ready report. | G1, G4 |
| R6. Reproduce offline | Real and synthetic examples have documented provenance and work offline. The data source receives credit. The interview script stays ignored. | G4 |
| R7. Demonstrate in the browser | The page labels synthetic data and presents the CLI's report and verified replay counts in English and Portuguese. The language button switches the visible report without changing the URL. | G1, G4 |

Use the standard library, stable ordering, nonzero error exit codes, and automated coverage of ingestion and comparison regressions. Update the usage docs when the public contract changes.

---

## Português (Brasil)

| Requisito | Aceitação | Meta |
| --- | --- | --- |
| R1. Capturar e ordenar | `capture` valida o GeoJSON antes de criar um arquivo novo. `ingest` usa `metadata.generated` e rejeita conteúdo distinto com data igual ou anterior à última captura. | G2, G4 |
| R2. Identificar mudanças | O boletim usa `feature.id`, compara magnitude, profundidade em km e status, e lista apenas IDs novos ou com diferenças nesses campos. | G1 |
| R3. Guardar observações | Ausência não gera exclusão. Ao reaparecer, o ID usa a última observação anterior. `null` permanece distinto de um valor conhecido. | G3 |
| R4. Importar de forma idempotente | Uma cópia byte a byte com outro nome também é ignorada. Captura e observações são gravadas juntas. Dados inválidos não alteram o conteúdo importado. | G2 |
| R5. Expor boletins equivalentes | Mensagens e boletins em inglês por padrão, com português disponível. Ambos usam a mesma comparação. O JSON v1 independe do idioma, distingue linha de base de boletim pronto, fornece datas UTC e inclui alterações. | G1, G4 |
| R6. Reproduzir o projeto | As amostras reais e sintéticas ficam identificadas e verificáveis offline. A fonte recebe crédito. O roteiro de entrevista fica ignorado. | G4 |
| R7. Demonstrar no navegador | A página identifica os dados sintéticos e apresenta o boletim da CLI e as contagens verificadas em inglês e português. O botão troca o idioma do boletim visível sem alterar a URL. | G1, G4 |

O padrão de qualidade inclui biblioteca padrão, erros com código de saída diferente de zero, ordenação estável e cobertura automatizada das regressões de ingestão e comparação. A documentação de uso acompanha qualquer mudança no contrato público.
