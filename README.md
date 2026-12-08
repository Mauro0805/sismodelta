# SismoDelta

[Português (Brasil)](docs/pt-BR/README.md)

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

## Data source

Credit to the U.S. Geological Survey. The feed updates every minute. USGS-produced data is in the U.S. public domain, and the agency requests attribution. [Feed](https://earthquake.usgs.gov/earthquakes/feed/v1.0/summary/4.5_week.geojson) · [Format and frequency](https://earthquake.usgs.gov/earthquakes/feed/v1.0/geojson.php) · [Copyrights and credits](https://www.usgs.gov/information-policies-and-instructions/copyrights-and-credits)
