# Project brief

[Português (Brasil)](#português-brasil)

SismoDelta is a change bulletin for maintainers of earthquake maps and bulletins. A rolling feed shows the latest records. Editors need to know which entries and revisions appeared between captures so they can decide what to update.

**Audience.** A maintainer who can run a CLI, and scripts that consume the JSON output.

**Scope.** Capture the global M4.5+ USGS feed for the past seven days, store observations in SQLite, compare exact catalog IDs, track magnitude, depth, and review status, and deliver text and JSON reports with an offline demo and a static portfolio page.

**Outside the current scope.** Forecasts, emergency alerts, a custom map, a live web service, scheduled capture, full catalog history, and automatic reconciliation of source IDs. The personal interview script stays local.

**Architecture.** Validate raw GeoJSON before import. SQLite keeps timestamped snapshots and observations. A query finds the last observation of each ID. Text and JSON render the same result. The [roadmap](ROADMAP.md) defines when the architecture should evolve.

The [goals](GOALS.md) define value and evidence. The [requirements](REQUIREMENTS.md) define the behavior that each delivery must preserve.

---

## Português (Brasil)

SismoDelta é um boletim de diferenças para quem mantém mapas e boletins sísmicos. O feed móvel oferece a visão atual dos registros. A equipe editorial precisa identificar as entradas e revisões entre capturas para decidir o que atualizar.

**Público primário.** Uma pessoa que mantém um mapa ou boletim e pode executar uma CLI. O JSON atende scripts que consomem o boletim.

**Dentro do escopo.** Captura do GeoJSON global M4,5+ dos últimos sete dias, armazenamento local em SQLite, comparação pelo ID do catálogo, três campos monitorados, relatório em texto e JSON e reprodução offline com amostras e uma página estática de portfólio.

**Fora do escopo.** Previsão, alertas de emergência, mapa próprio, serviço web ao vivo, coleta agendada, catálogo histórico completo e reconciliação automática de IDs de fornecedores. O roteiro pessoal de entrevista fica em arquivo local ignorado.

**Arquitetura atual.** O GeoJSON bruto é validado. O SQLite guarda as capturas e observações datadas. Uma consulta encontra a última observação anterior de cada ID. Texto e JSON usam o mesmo resultado. Uma eventual separação em módulos segue os critérios do [roadmap](ROADMAP.md).

As [metas](GOALS.md) descrevem a evidência de valor. Os [requisitos](REQUIREMENTS.md) definem o comportamento que a entrega deve preservar.
