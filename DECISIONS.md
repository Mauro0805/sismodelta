# Decisions

| ID | Decision | Rationale and consequences |
| --- | --- | --- |
| D1 | Use the weekly USGS global M4.5+ feed. | It matches the scope and has a documented format. The comparison reflects captured observations. [GeoJSON format](https://earthquake.usgs.gov/earthquakes/feed/v1.0/geojson.php) |
| D2 | Match exact `feature.id` and keep the latest prior observation. | Results are traceable to the input. The preferred ID can change. Assess aliases only with real examples and conflict rules. [ComCat event terms](https://earthquake.usgs.gov/data/comcat/data-eventterms.php#id) |
| D3 | Store snapshots and observations in SQLite and hash the original bytes. | Transactions keep imports consistent. SHA-256 detects exact replays. Explicit ordering protects the history from stale imports. |
| D4 | Offer text and versioned JSON from a single comparison. | Readers and scripts see equivalent results. Incompatible JSON changes require a new schema version. |
| D5 | Keep frozen real captures and labeled synthetic fixtures. | Real files verify feed compatibility. Synthetic data guarantees a repeatable demo. The interview script stays local. [USGS credits](https://www.usgs.gov/information-policies-and-instructions/copyrights-and-credits) |
| D6 | English is canonical, with Brazilian Portuguese as a secondary language. | The repository root serves English readers. Translations live in `docs/pt-BR/`. The CLI localizes project messages while retaining original source values and a stable JSON schema. |
