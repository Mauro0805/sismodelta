# Requisitos e critérios de aceitação

| Requisito | Aceitação | Meta |
| --- | --- | --- |
| R1. Capturar e ordenar | `capture` valida o GeoJSON antes de criar um arquivo novo. `ingest` usa `metadata.generated` e rejeita conteúdo distinto com data igual ou anterior à última captura. | G2, G4 |
| R2. Identificar mudanças | O boletim usa `feature.id`, compara magnitude, profundidade em km e status, e lista apenas IDs novos ou com diferenças nesses campos. | G1 |
| R3. Guardar observações | Ausência não gera exclusão. Ao reaparecer, o ID usa a última observação anterior. `null` permanece distinto de um valor conhecido. | G3 |
| R4. Importar de forma idempotente | Uma cópia byte a byte com outro nome também é ignorada. Captura e observações são gravadas juntas. Dados inválidos não alteram o conteúdo importado. | G2 |
| R5. Expor boletins equivalentes | Mensagens e boletins em inglês por padrão, com português disponível. Ambos usam a mesma comparação. O JSON v1 independe do idioma, distingue linha de base de boletim pronto, fornece datas UTC e inclui alterações. | G1, G4 |
| R6. Reproduzir o projeto | As amostras reais e sintéticas ficam identificadas e verificáveis offline. A fonte recebe crédito. O roteiro de entrevista fica ignorado. | G4 |

O padrão de qualidade inclui biblioteca padrão, erros com código de saída diferente de zero, ordenação estável e cobertura automatizada das regressões de ingestão e comparação. A documentação de uso acompanha qualquer mudança no contrato público.
