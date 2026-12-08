import argparse
import hashlib
import json
import math
import sqlite3
import sys
from contextlib import closing
from datetime import datetime, timezone
from pathlib import Path
from urllib.request import urlopen


FEED = "https://earthquake.usgs.gov/earthquakes/feed/v1.0/summary/4.5_week.geojson"
FIELDS = ("magnitude", "depth", "status")
MESSAGES = {
    "en": {
        "capture": "Snapshot {time} saved to {path} ({count} records).",
        "ingest": "Snapshot {time} imported with {count} observations.",
        "replay": "File already processed. 0 snapshots and 0 observations added.",
        "baseline": "Import two snapshots to generate the bulletin. The first establishes the baseline.",
        "title": "Earthquake bulletin",
        "new": "New",
        "revised": "Revised",
        "total": "Total | New {new} | Revised {revised}",
        "missing": "unavailable",
        "missing_place": "location unavailable",
        "depth": "depth",
        "source": "Feed source",
        "error": "Error",
    },
    "pt-BR": {
        "capture": "Captura {time} gravada em {path} ({count} registros).",
        "ingest": "Captura {time} importada com {count} observações.",
        "replay": "Arquivo já processado. 0 capturas e 0 observações adicionadas.",
        "baseline": "Importe duas capturas para gerar o boletim. A primeira estabelece a linha de base.",
        "title": "Boletim de terremotos",
        "new": "Novo",
        "revised": "Revisão",
        "total": "Total | Novos {new} | Revisados {revised}",
        "missing": "sem dado",
        "missing_place": "local sem dado",
        "depth": "profundidade",
        "source": "Fonte do feed",
        "error": "Erro",
    },
}
SCHEMA = """
CREATE TABLE IF NOT EXISTS snapshot (
    generated INTEGER PRIMARY KEY,
    digest TEXT NOT NULL UNIQUE
);
CREATE TABLE IF NOT EXISTS observation (
    generated INTEGER NOT NULL REFERENCES snapshot(generated),
    event_id TEXT NOT NULL,
    place TEXT,
    magnitude REAL,
    depth REAL,
    status TEXT,
    PRIMARY KEY (generated, event_id)
);
CREATE INDEX IF NOT EXISTS observation_history ON observation (event_id, generated);
"""


class SnapshotError(ValueError):
    def __init__(self, english, portuguese):
        super().__init__(english)
        self.portuguese = portuguese


def read_snapshot(raw):
    feed = json.loads(raw)
    generated = feed["metadata"]["generated"]
    features = feed["features"]
    if feed["type"] != "FeatureCollection" or not isinstance(features, list):
        raise SnapshotError("Expected a USGS FeatureCollection.", "Esperava uma FeatureCollection do USGS.")
    if type(generated) is not int or generated <= 0:
        raise SnapshotError(
            "metadata.generated must be milliseconds since the Unix epoch.",
            "metadata.generated deve conter milissegundos desde a época Unix.",
        )
    timestamp(generated)
    if feed["metadata"].get("status", 200) != 200:
        raise SnapshotError("metadata.status indicates a source failure.", "metadata.status indica falha na origem.")
    if feed["metadata"].get("count", len(features)) != len(features):
        raise SnapshotError("metadata.count does not match the record count.", "metadata.count diverge do número de registros.")

    observations = {}
    for feature in features:
        event_id = feature["id"]
        if not isinstance(event_id, str) or not event_id.strip() or event_id in observations:
            raise SnapshotError(f"Invalid or duplicate ID: {event_id!r}.", f"ID inválido ou repetido: {event_id!r}.")
        properties = feature["properties"]
        magnitude = properties["mag"]
        geometry = feature["geometry"]
        coordinates = geometry["coordinates"]
        if geometry["type"] != "Point" or not isinstance(coordinates, list) or len(coordinates) < 3:
            raise SnapshotError(f"Invalid geometry for {event_id}.", f"Geometria inválida em {event_id}.")
        depth = coordinates[2]
        status = properties["status"]
        place = properties.get("place")
        for value in (magnitude, depth):
            if value is not None and (type(value) not in (int, float) or not math.isfinite(value)):
                raise SnapshotError(f"Invalid magnitude or depth for {event_id}.", f"Magnitude ou profundidade inválida em {event_id}.")
        for value in (status, place):
            if value is not None and not isinstance(value, str):
                raise SnapshotError(f"Invalid status or location for {event_id}.", f"Status ou local inválido em {event_id}.")
        observations[event_id] = (place, magnitude, depth, status)
    return generated, observations


def timestamp(generated):
    return datetime.fromtimestamp(generated / 1000, timezone.utc).isoformat().replace("+00:00", "Z")


def capture(path, messages=MESSAGES["en"]):
    with urlopen(FEED, timeout=20) as response:
        raw = response.read()
    generated, observations = read_snapshot(raw)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("xb") as output:
        output.write(raw)
    print(messages["capture"].format(time=timestamp(generated), path=path, count=len(observations)))


def ingest(db, path, messages):
    raw = path.read_bytes()
    generated, observations = read_snapshot(raw)
    digest = hashlib.sha256(raw).hexdigest()
    with db:
        db.execute("BEGIN IMMEDIATE")
        if db.execute("SELECT 1 FROM snapshot WHERE digest = ?", (digest,)).fetchone():
            print(messages["replay"])
            return
        latest = db.execute("SELECT MAX(generated) FROM snapshot").fetchone()[0]
        if latest is not None and generated <= latest:
            raise SnapshotError(
                "The snapshot's metadata.generated must be later than the last import.",
                "A captura deve ter metadata.generated posterior à última importação.",
            )
        db.execute("INSERT INTO snapshot VALUES (?, ?)", (generated, digest))
        db.executemany(
            "INSERT INTO observation VALUES (?, ?, ?, ?, ?, ?)",
            ((generated, event_id, *values) for event_id, values in observations.items()),
        )
    print(messages["ingest"].format(time=timestamp(generated), count=len(observations)))


def display(field, value, messages):
    if value is None:
        return messages["missing"]
    if field == "depth":
        return f"{value} km"
    return str(value)


def build_report(db):
    periods = db.execute("SELECT generated FROM snapshot ORDER BY generated DESC LIMIT 2").fetchall()
    bulletin = {
        "schema_version": 1,
        "source_feed": FEED,
        "previous_generated_at": None,
        "current_generated_at": timestamp(periods[0][0]) if periods else None,
        "ready": len(periods) == 2,
        "counts": {"new": 0, "revised": 0},
        "events": [],
    }
    if len(periods) < 2:
        return bulletin
    current, previous = (row[0] for row in periods)
    bulletin["previous_generated_at"] = timestamp(previous)
    rows = db.execute(
        """
        SELECT current.*, prior.event_id AS seen,
               prior.magnitude AS prior_magnitude, prior.depth AS prior_depth,
               prior.status AS prior_status
        FROM observation AS current
        LEFT JOIN observation AS prior ON prior.event_id = current.event_id
          AND prior.generated = (
              SELECT MAX(history.generated) FROM observation AS history
              WHERE history.event_id = current.event_id AND history.generated < current.generated
          )
        WHERE current.generated = ?
        ORDER BY prior.event_id IS NOT NULL, current.event_id
        """,
        (current,),
    )
    for row in rows:
        values = {field: row[field] for field in FIELDS}
        event = {"id": row["event_id"], "place": row["place"], "values": values}
        if row["seen"] is None:
            bulletin["counts"]["new"] += 1
            bulletin["events"].append({**event, "kind": "new", "changes": {}})
        else:
            changes = {
                field: {"before": row["prior_" + field], "after": values[field]}
                for field in FIELDS
                if values[field] != row["prior_" + field]
            }
            if changes:
                bulletin["counts"]["revised"] += 1
                bulletin["events"].append({**event, "kind": "revised", "changes": changes})
    return bulletin


def print_report(bulletin, messages):
    if not bulletin["ready"]:
        print(messages["baseline"])
        return

    print(f"{messages['title']} | {bulletin['previous_generated_at']} -> {bulletin['current_generated_at']}")
    for event in bulletin["events"]:
        label = f"{event['id']} / {event['place'] or messages['missing_place']}"
        if event["kind"] == "new":
            details = ", ".join(
                f"{messages.get(field, field)} {display(field, event['values'][field], messages)}" for field in FIELDS
            )
        else:
            details = ", ".join(
                f"{messages.get(field, field)} {display(field, change['before'], messages)}"
                f" -> {display(field, change['after'], messages)}"
                for field, change in event["changes"].items()
            )
        print(f"- {messages[event['kind']]} | {label} | {details}")
    print(messages["total"].format(**bulletin["counts"]))
    print(f"{messages['source']} | U.S. Geological Survey | {bulletin['source_feed']}")


def main():
    parser = argparse.ArgumentParser(description="Compare USGS earthquake feed snapshots.")
    parser.add_argument("--db", type=Path, default=Path("earthquakes.sqlite"))
    parser.add_argument("--lang", choices=MESSAGES, default="en", help="output language (default: en)")
    commands = parser.add_subparsers(dest="command", required=True)
    for command in ("capture", "ingest"):
        commands.add_parser(command).add_argument("file", type=Path)
    commands.add_parser("report").add_argument("--format", choices=("text", "json"), default="text")
    args = parser.parse_args()
    messages = MESSAGES[args.lang]

    try:
        if args.command == "capture":
            capture(args.file, messages)
            return 0
        with closing(sqlite3.connect(args.db)) as db:
            db.execute("PRAGMA foreign_keys = ON")
            db.executescript(SCHEMA)
            db.row_factory = sqlite3.Row
            if args.command == "ingest":
                ingest(db, args.file, messages)
            else:
                bulletin = build_report(db)
                if args.format == "json":
                    print(json.dumps(bulletin, indent=2))
                else:
                    print_report(bulletin, messages)
    except (OSError, ValueError, OverflowError, KeyError, TypeError, IndexError, sqlite3.Error) as error:
        detail = error.portuguese if args.lang == "pt-BR" and isinstance(error, SnapshotError) else str(error)
        print(f"{messages['error']}: {detail}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
