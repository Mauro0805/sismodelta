# Decisions

[Português (Brasil)](#português-brasil)

| ID | Decision | Rationale and consequences |
| --- | --- | --- |
| D1 | Use the weekly USGS global M4.5+ feed. | It matches the scope and has a documented format. The comparison reflects captured observations. [GeoJSON format](https://earthquake.usgs.gov/earthquakes/feed/v1.0/geojson.php) |
| D2 | Match exact `feature.id` and keep the latest prior observation. | Results are traceable to the input. The preferred ID can change. Assess aliases only with real examples and conflict rules. [ComCat event terms](https://earthquake.usgs.gov/data/comcat/data-eventterms.php#id) |
| D3 | Store snapshots and observations in SQLite and hash the original bytes. | Transactions keep imports consistent. SHA-256 detects exact replays. Explicit ordering protects the history from stale imports. |
| D4 | Offer text and versioned JSON from a single comparison. | Readers and scripts see equivalent results. Incompatible JSON changes require a new schema version. |
| D5 | Keep frozen real captures and labeled synthetic fixtures. | Real files verify feed compatibility. Synthetic data guarantees a repeatable demo. The interview script stays local. [USGS credits](https://www.usgs.gov/information-policies-and-instructions/copyrights-and-credits) |
| D6 | English is canonical, with Brazilian Portuguese as a secondary language. | Each document starts in English and includes the translation below. The CLI localizes project messages while retaining original source values and a stable JSON schema. |
| D7 | Publish a static demo on GitHub Pages. | The site presents the existing CLI's report and verified SQLite replay counts in both languages. |

---

## Português (Brasil)

| ID | Decisão | Motivo e consequência |
| --- | --- | --- |
| D1 | Usar o feed oficial USGS M4,5+ de sete dias. | A entrada já atende ao recorte e tem formato documentado. Cada boletim reflete apenas o que foi observado nas capturas. [Formato GeoJSON](https://earthquake.usgs.gov/earthquakes/feed/v1.0/geojson.php) |
| D2 | Comparar por `feature.id` e manter a última observação anterior. | O resultado pode ser rastreado ao arquivo bruto. O USGS pode trocar o ID preferencial. Avaliar `properties.ids` exige evidência de casos reais de troca e regras para conflitos. [Termos do catálogo](https://earthquake.usgs.gov/data/comcat/data-eventterms.php#id) |
| D3 | Persistir capturas e observações em SQLite e usar SHA-256 do arquivo. | A transação preserva consistência. O hash identifica reprocessamento exato. Ordenação explícita evita reescrever o histórico ao receber um arquivo antigo. |
| D4 | Manter texto padrão e adicionar JSON versionado. | Leitura rápida no terminal e integração com scripts usam o mesmo resultado. Mudanças incompatíveis no JSON exigem nova versão do contrato. |
| D5 | Incluir capturas reais congeladas e amostras sintéticas. | O material real comprova a leitura do feed. O material sintético garante um exemplo com diferenças. O roteiro pessoal continua local. [Créditos do USGS](https://www.usgs.gov/information-policies-and-instructions/copyrights-and-credits) |
| D6 | Adotar inglês como idioma principal e português brasileiro como secundário. | Cada documento começa em inglês e traz a tradução abaixo. A CLI localiza mensagens do projeto e preserva os valores da fonte e o contrato JSON. |
| D7 | Publicar uma demo estática no GitHub Pages. | A página apresenta o boletim da CLI e as contagens de reprocessamento verificadas no SQLite nos dois idiomas. |
