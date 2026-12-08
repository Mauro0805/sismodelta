# SismoDelta

[Português (Brasil)](#português-brasil) · [Open the live demo](https://mauro0805.github.io/sismodelta/)

SismoDelta compares two versions of the USGS global M4.5+ earthquake feed. It shows which event IDs are new and which records have a revised magnitude, depth, or review status. It's for people who maintain earthquake maps and bulletins and want to avoid comparing spreadsheets by hand.

Requires Python 3.12 or newer with its built-in SQLite module. Downloading the feed requires internet access. The comparison, the bundled examples, and the tests run offline.

## Five-command demo

Start at the repository root with a fresh database. The fixtures in `demo/` are synthetic.

```sh
python bulletin.py --db demo.sqlite ingest demo/first.geojson
python bulletin.py --db demo.sqlite ingest demo/second.geojson
python bulletin.py --db demo.sqlite report
python bulletin.py --db demo.sqlite ingest demo/second.geojson
python bulletin.py --db demo.sqlite report --format json
```

The report shows one new event and one revision. In the revised record, magnitude changes from 4.8 to 5.1, depth changes from 12.0 km to 18.4 km, and status changes from `automatic` to `reviewed`. Reprocessing adds zero snapshots and zero observations.

English is the default. Pass `--lang pt-BR` before the subcommand to show messages and text reports in Brazilian Portuguese. JSON keys, event IDs, and source field values are identical in both languages.

```sh
python bulletin.py --db demo.sqlite --lang pt-BR report
```

## Machine-readable reports

`report --format json` returns `schema_version`, `source_feed`, `ready`, `previous_generated_at` and `current_generated_at` in UTC, `counts`, and `events`. Events have an `id`, `place`, `kind` (`new` or `revised`), current `values`, and a `changes` object with `before` and `after` for each changed field. Depth is in kilometers. Missing values are `null`. A new event has no changed fields. Before the second snapshot, `ready` is `false` and counts are zero.

## Replay real captures

The bundled snapshots were generated on December 4, 2026, at 18:52:43 and 18:53:23 UTC. Each contains 130 records. The comparison yields zero new IDs and zero revisions to tracked fields.

```sh
python bulletin.py --db live.sqlite ingest snapshots/first.geojson
python bulletin.py --db live.sqlite ingest snapshots/second.geojson
python bulletin.py --db live.sqlite report
```

To collect new data, run `python bulletin.py capture snapshots/next-first.geojson`, then run it again with a different path and a later `metadata.generated` value. Import the two files in chronological order into a fresh database.

## Comparison rules

- The first snapshot establishes the baseline. Later imports follow `metadata.generated`.
- Every `feature.id` in the latest snapshot is compared with its last observation. A new ID can refer to an earthquake that occurred before the previous bulletin.
- Missing IDs stay in history. If an ID returns, comparison resumes from its last observation.
- SHA-256 detects byte-identical replays, even under another filename. Each import is transactional.
- The preferred USGS ID can change, so a change of ID can surface as a new entry. Revisions between captures can go unobserved. [ComCat event terms](https://earthquake.usgs.gov/data/comcat/data-eventterms.php#id)

## Tests and maintenance

```sh
python -m unittest discover -s tests -v
```

GitHub Actions runs the same offline tests on Windows and Linux with Python 3.12 and 3.14. For purpose and scope, see the [project brief](PROJECT_BRIEF.md). For maintenance and handoff, see the [working guide](AGENTS.md).

## Build the demo

Run `python site/build.py`, then serve the result with `python -m http.server --bind 127.0.0.1 --directory site-dist`. The build renders the CLI report and verifies that replay leaves the report and the SQLite row counts identical.

## Data source

Credit to the U.S. Geological Survey. The feed updates every minute. USGS-produced data is in the U.S. public domain, and the agency requests attribution. [Feed](https://earthquake.usgs.gov/earthquakes/feed/v1.0/summary/4.5_week.geojson) · [Format and frequency](https://earthquake.usgs.gov/earthquakes/feed/v1.0/geojson.php) · [Copyrights and credits](https://www.usgs.gov/information-policies-and-instructions/copyrights-and-credits)

---

## Português (Brasil)

[Abrir a demo no GitHub Pages](https://mauro0805.github.io/sismodelta/)

SismoDelta mostra o que mudou nos registros de terremotos desde a captura anterior. Quem mantém um mapa ou boletim pode ver quais IDs entraram no feed e quais tiveram magnitude, profundidade ou status de revisão alterados, sem comparar planilhas.

Usa o feed global M4,5+ dos últimos sete dias do USGS. Requer Python 3.12 ou superior com o módulo `sqlite3` da biblioteca padrão. A captura exige acesso à internet. A comparação e a demonstração funcionam offline.

### Demonstração em cinco comandos

Na raiz do repositório, comece com um banco vazio. As amostras em `demo/` são sintéticas. Inglês é o idioma padrão. Passe `--lang pt-BR` antes do subcomando para obter mensagens e boletins em português.

```sh
python bulletin.py --db demo.sqlite --lang pt-BR ingest demo/first.geojson
python bulletin.py --db demo.sqlite --lang pt-BR ingest demo/second.geojson
python bulletin.py --db demo.sqlite --lang pt-BR report
python bulletin.py --db demo.sqlite --lang pt-BR ingest demo/second.geojson
python bulletin.py --db demo.sqlite report --format json
```

```text
- Novo | demo-novo / Região de demonstração C | magnitude 4.7, profundidade 10.0 km, status automatic
- Revisão | demo-revisado / Região de demonstração A | magnitude 4.8 -> 5.1, profundidade 12.0 km -> 18.4 km, status automatic -> reviewed
Total | Novos 1 | Revisados 1
```

O reprocessamento adiciona zero capturas e zero observações. O boletim em texto permanece igual.

### Integração em JSON

`report --format json` imprime um objeto JSON com `schema_version`, `source_feed`, `ready`, as datas UTC das duas capturas em `previous_generated_at` e `current_generated_at`, `counts` e `events`. Cada evento tem `id`, `place`, `kind` (`new` ou `revised`), os valores atuais em `values` e as diferenças em `changes`, com `before` e `after`. `depth` está em quilômetros e `null` representa um valor indisponível. `changes` é vazio para um ID novo. Antes da segunda captura, `ready` é `false` e os totais são zero. As chaves do JSON, IDs e valores da fonte são iguais nos dois idiomas.

### Reprodução com capturas reais

As duas capturas em `snapshots/` foram geradas em 4 de dezembro de 2026 às 15h52min43s e 15h53min23s de São Paulo, segundo `metadata.generated`. Cada uma contém 130 registros. Nesse intervalo o boletim indica zero eventos novos e zero revisões nos campos monitorados. O boletim exibe as datas em UTC.

```sh
python bulletin.py --db live.sqlite ingest snapshots/first.geojson
python bulletin.py --db live.sqlite ingest snapshots/second.geojson
python bulletin.py --db live.sqlite report
```

Para coletar outras duas capturas, execute os comandos de captura em momentos diferentes. Confirme que a segunda tem um `metadata.generated` posterior. Use um banco vazio para iniciar a comparação com esse novo par.

```sh
python bulletin.py capture snapshots/next-first.geojson
python bulletin.py capture snapshots/next-second.geojson
python bulletin.py --db next.sqlite ingest snapshots/next-first.geojson
python bulletin.py --db next.sqlite ingest snapshots/next-second.geojson
python bulletin.py --db next.sqlite report
```

### Regras de comparação

- A primeira captura estabelece a linha de base. As importações seguintes seguem a ordem de `metadata.generated`.
- Para cada `feature.id` presente na captura atual, o SQLite busca a última observação anterior. Um ID sem histórico aparece como novo, mesmo quando o terremoto ocorreu antes do último boletim.
- Registros ausentes ficam fora do boletim e permanecem no histórico. Se um ID reaparecer, a comparação usa seus últimos valores observados.
- O SHA-256 identifica reprocessamentos do mesmo conteúdo, mesmo com outro nome de arquivo. Cada importação grava a captura e suas observações em uma transação.
- O identificador preferencial do USGS pode mudar. A comparação usa o ID exato, então uma troca de ID pode aparecer como entrada nova. O boletim também só observa as versões presentes nas capturas feitas. [Campos do catálogo ComCat](https://earthquake.usgs.gov/data/comcat/data-eventterms.php#id)

### Testes e manutenção

```sh
python -m unittest discover -s tests -v
```

Os mesmos testes offline rodam no GitHub Actions em Windows e Linux com Python 3.12 e 3.14. Para contexto de produto e manutenção, comece pelo [resumo do projeto](PROJECT_BRIEF.md) e pelo [guia de trabalho](AGENTS.md).

### Gerar a demo

Rode `python site/build.py` e sirva o resultado com `python -m http.server --bind 127.0.0.1 --directory site-dist`. O build apresenta o boletim da CLI e verifica que o reprocessamento mantém o boletim e as contagens do SQLite idênticos.

### Fonte

Crédito dos dados reais ao U.S. Geological Survey (USGS). O feed é atualizado a cada minuto. O USGS informa que os dados que produz são de domínio público nos Estados Unidos e solicita crédito à fonte. [Feed GeoJSON](https://earthquake.usgs.gov/earthquakes/feed/v1.0/summary/4.5_week.geojson) · [Formato e frequência](https://earthquake.usgs.gov/earthquakes/feed/v1.0/geojson.php) · [Direitos e créditos](https://www.usgs.gov/information-policies-and-instructions/copyrights-and-credits)
