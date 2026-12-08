# Decisões

| ID | Decisão | Motivo e consequência |
| --- | --- | --- |
| D1 | Usar o feed oficial USGS M4,5+ de sete dias. | A entrada já atende ao recorte e tem formato documentado. Cada boletim reflete apenas o que foi observado nas capturas. [Formato GeoJSON](https://earthquake.usgs.gov/earthquakes/feed/v1.0/geojson.php) |
| D2 | Comparar por `feature.id` e manter a última observação anterior. | O resultado pode ser rastreado ao arquivo bruto. O USGS pode trocar o ID preferencial. Avaliar `properties.ids` exige evidência de casos reais de troca e regras para conflitos. [Termos do catálogo](https://earthquake.usgs.gov/data/comcat/data-eventterms.php#id) |
| D3 | Persistir capturas e observações em SQLite e usar SHA-256 do arquivo. | A transação preserva consistência. O hash identifica reprocessamento exato. Ordenação explícita evita reescrever o histórico ao receber um arquivo antigo. |
| D4 | Manter texto padrão e adicionar JSON versionado. | Leitura rápida no terminal e integração com scripts usam o mesmo resultado. Mudanças incompatíveis no JSON exigem nova versão do contrato. |
| D5 | Incluir capturas reais congeladas e amostras sintéticas. | O material real comprova a leitura do feed. O material sintético garante um exemplo com diferenças. O roteiro pessoal continua local. [Créditos do USGS](https://www.usgs.gov/information-policies-and-instructions/copyrights-and-credits) |
| D6 | Adotar inglês como idioma principal e português brasileiro como secundário. | A raiz contém a documentação canônica. As traduções vivem em `docs/pt-BR/`. A CLI localiza mensagens do projeto e preserva os valores da fonte e o contrato JSON. |
