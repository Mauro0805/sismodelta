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
FIELDS = {"magnitude": "magnitude", "depth": "profundidade", "status": "status"}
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


def read_snapshot(raw):
    feed = json.loads(raw)
    generated = feed["metadata"]["generated"]
    features = feed["features"]
    if feed["type"] != "FeatureCollection" or not isinstance(features, list):
        raise ValueError("Esperava uma FeatureCollection do USGS.")
    if type(generated) is not int or generated <= 0:
        raise ValueError("metadata.generated deve conter milissegundos desde a época Unix.")
    timestamp(generated)
    if feed["metadata"].get("status", 200) != 200:
        raise ValueError("metadata.status indica falha na origem.")
    if feed["metadata"].get("count", len(features)) != len(features):
        raise ValueError("metadata.count diverge do número de registros.")

    observations = {}
    for feature in features:
        event_id = feature["id"]
        if not isinstance(event_id, str) or not event_id.strip() or event_id in observations:
            raise ValueError(f"ID inválido ou repetido: {event_id!r}.")
        properties = feature["properties"]
        magnitude = properties["mag"]
        geometry = feature["geometry"]
        coordinates = geometry["coordinates"]
        if geometry["type"] != "Point" or not isinstance(coordinates, list) or len(coordinates) < 3:
            raise ValueError(f"Geometria inválida em {event_id}.")
        depth = coordinates[2]
        status = properties["status"]
        place = properties.get("place")
        for value in (magnitude, depth):
            if value is not None and (type(value) not in (int, float) or not math.isfinite(value)):
                raise ValueError(f"Magnitude ou profundidade inválida em {event_id}.")
        for value in (status, place):
            if value is not None and not isinstance(value, str):
                raise ValueError(f"Status ou local inválido em {event_id}.")
        observations[event_id] = (place, magnitude, depth, status)
    return generated, observations


def timestamp(generated):
    return datetime.fromtimestamp(generated / 1000, timezone.utc).isoformat().replace("+00:00", "Z")


def capture(path):
    with urlopen(FEED, timeout=20) as response:
        raw = response.read()
    generated, observations = read_snapshot(raw)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("xb") as output:
        output.write(raw)
    print(f"Captura {timestamp(generated)} gravada em {path} ({len(observations)} registros).")


def ingest(db, path):
    raw = path.read_bytes()
    generated, observations = read_snapshot(raw)
    digest = hashlib.sha256(raw).hexdigest()
    with db:
        db.execute("BEGIN IMMEDIATE")
        if db.execute("SELECT 1 FROM snapshot WHERE digest = ?", (digest,)).fetchone():
            print("Arquivo já processado. 0 capturas e 0 observações adicionadas.")
            return
        latest = db.execute("SELECT MAX(generated) FROM snapshot").fetchone()[0]
        if latest is not None and generated <= latest:
            raise ValueError("A captura deve ter metadata.generated posterior à última importação.")
        db.execute("INSERT INTO snapshot VALUES (?, ?)", (generated, digest))
        db.executemany(
            "INSERT INTO observation VALUES (?, ?, ?, ?, ?, ?)",
            ((generated, event_id, *values) for event_id, values in observations.items()),
        )
    print(f"Captura {timestamp(generated)} importada com {len(observations)} observações.")


def display(field, value):
    if value is None:
        return "sem dado"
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


def print_report(bulletin):
    if not bulletin["ready"]:
        print("Importe duas capturas para gerar o boletim. A primeira estabelece a linha de base.")
        return

    print(f"Boletim de terremotos | {bulletin['previous_generated_at']} -> {bulletin['current_generated_at']}")
    for event in bulletin["events"]:
        label = f"{event['id']} / {event['place'] or 'local sem dado'}"
        if event["kind"] == "new":
            details = ", ".join(
                f"{name} {display(field, event['values'][field])}" for field, name in FIELDS.items()
            )
            print(f"- Novo | {label} | {details}")
        else:
            details = ", ".join(
                f"{FIELDS[field]} {display(field, change['before'])} -> {display(field, change['after'])}"
                for field, change in event["changes"].items()
            )
            print(f"- Revisão | {label} | {details}")
    counts = bulletin["counts"]
    print(f"Total | Novos {counts['new']} | Revisados {counts['revised']}")
    print(f"Fonte do feed | U.S. Geological Survey | {bulletin['source_feed']}")


def main():
    parser = argparse.ArgumentParser(description="Compara capturas do feed de terremotos do USGS.")
    parser.add_argument("--db", type=Path, default=Path("earthquakes.sqlite"))
    commands = parser.add_subparsers(dest="command", required=True)
    for command in ("capture", "ingest"):
        commands.add_parser(command).add_argument("file", type=Path)
    commands.add_parser("report").add_argument("--format", choices=("text", "json"), default="text")
    args = parser.parse_args()

    try:
        if args.command == "capture":
            capture(args.file)
            return 0
        with closing(sqlite3.connect(args.db)) as db:
            db.execute("PRAGMA foreign_keys = ON")
            db.executescript(SCHEMA)
            db.row_factory = sqlite3.Row
            if args.command == "ingest":
                ingest(db, args.file)
            else:
                bulletin = build_report(db)
                if args.format == "json":
                    print(json.dumps(bulletin, indent=2))
                else:
                    print_report(bulletin)
    except (OSError, ValueError, OverflowError, KeyError, TypeError, IndexError, sqlite3.Error) as error:
        print(f"Erro: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
