import argparse
import json
import shutil
import sqlite3
import subprocess
import sys
from contextlib import closing
from html import escape
from pathlib import Path
from string import Template
from tempfile import TemporaryDirectory


HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
COPY = {
    "en": {
        "language": "en",
        "anchor": "english",
        "title": "What changed in the earthquake feed?",
        "intro": "Compare two captured versions of a rolling earthquake feed. See new records, revised fields, and what happens when the same file is imported again.",
        "example": "Synthetic example",
        "window": "Snapshots compared",
        "new": "New records",
        "revised": "Revised records",
        "field": "Field",
        "before": "Before",
        "after": "After",
        "value": "Value",
        "depth": "Depth",
        "magnitude": "Magnitude",
        "status": "Review status",
        "missing": "Unavailable",
        "replay_heading": "What happens on reimport?",
        "replay_summary": "Show reimport result",
        "replay_result": "The bulletin was identical after the second snapshot was imported again.",
        "counts": "Snapshots",
        "observations": "Observations",
        "json": "View bulletin JSON",
        "source": "Feed and field definitions",
    },
    "pt-BR": {
        "language": "pt-BR",
        "anchor": "portugues",
        "title": "O que mudou nos registros de terremotos?",
        "intro": "Compare duas capturas do feed. Veja os registros novos, os campos revisados e o que acontece ao importar o mesmo arquivo de novo.",
        "example": "Exemplo sintético",
        "window": "Capturas comparadas",
        "new": "Registros novos",
        "revised": "Registros revisados",
        "field": "Campo",
        "before": "Antes",
        "after": "Depois",
        "value": "Valor",
        "depth": "Profundidade",
        "magnitude": "Magnitude",
        "status": "Status de revisão",
        "missing": "Indisponível",
        "replay_heading": "O que acontece ao reprocessar?",
        "replay_summary": "Ver resultado do reprocessamento",
        "replay_result": "O boletim ficou idêntico depois de importar a segunda captura novamente.",
        "counts": "Capturas",
        "observations": "Observações",
        "json": "Ver o boletim em JSON",
        "source": "Feed e definição dos campos",
    },
}


def run_cli(db, *args):
    return subprocess.run(
        [sys.executable, "-X", "utf8", str(ROOT / "bulletin.py"), "--db", str(db), *args],
        cwd=ROOT, check=True, capture_output=True, encoding="utf-8", timeout=30,
    ).stdout


def count_rows(db):
    with closing(sqlite3.connect(db)) as connection:
        return connection.execute(
            "SELECT (SELECT COUNT(*) FROM snapshot), (SELECT COUNT(*) FROM observation)"
        ).fetchone()


def capture_demo():
    with TemporaryDirectory() as temp:
        db = Path(temp) / "demo.sqlite"
        run_cli(db, "ingest", "demo/first.geojson")
        run_cli(db, "ingest", "demo/second.geojson")
        before = run_cli(db, "report", "--format", "json")
        previous_counts = count_rows(db)
        run_cli(db, "ingest", "demo/second.geojson")
        final_counts = count_rows(db)
        if before != run_cli(db, "report", "--format", "json") or previous_counts != final_counts:
            raise RuntimeError("Reimport changed the demo bulletin or database counts.")
    return before, previous_counts, final_counts


def format_value(field, value, copy):
    if value is None:
        return copy["missing"]
    return escape(f"{value} km" if field == "depth" else str(value))


def render_event(event, copy, heading):
    rows = []
    if event["kind"] == "new":
        headers = (copy["field"], copy["value"])
        for field, value in event["values"].items():
            rows.append((copy[field], format_value(field, value, copy)))
    else:
        headers = (copy["field"], copy["before"], copy["after"])
        for field, values in event["changes"].items():
            rows.append((copy[field], format_value(field, values["before"], copy), format_value(field, values["after"], copy)))
    table_header = "".join(f'<th scope="col">{heading}</th>' for heading in headers)
    table_rows = "".join(
        f'<tr><th scope="row">{label}</th>' + "".join(f"<td>{value}</td>" for value in values) + "</tr>"
        for label, *values in rows
    )
    event_id = escape(event["id"])
    place = escape(event["place"] or copy["missing"])
    return (
        f'<article class="event"><{heading} class="event-title">{event_id}</{heading}><p>{place}</p>'
        f'<table aria-label="{event_id}"><thead><tr>{table_header}</tr></thead>'
        f"<tbody>{table_rows}</tbody></table></article>"
    )


def render_section(template, bulletin, previous_counts, final_counts, copy):
    parameters = dict(copy)
    parameters.update(title_tag="h1", section_tag="h2", visibility="" if copy["language"] == "en" else " hidden")
    for name, report_key in (("first", "previous_generated_at"), ("second", "current_generated_at")):
        instant = bulletin[report_key]
        parameters[f"{name}_iso"] = instant
        parameters[f"{name}_date"] = instant.replace("T", " ").replace("Z", " UTC")
    for kind in ("new", "revised"):
        parameters[f"{kind}_count"] = bulletin["counts"][kind]
        parameters[f"{kind}_events"] = "".join(
            render_event(event, copy, "h3") for event in bulletin["events"] if event["kind"] == kind
        )
    parameters.update(
        snapshots_before=previous_counts[0], snapshots_after=final_counts[0],
        observations_before=previous_counts[1], observations_after=final_counts[1],
    )
    return template.substitute(parameters)


def main():
    parser = argparse.ArgumentParser(description="Build the static SismoDelta portfolio demo.")
    parser.add_argument("--output", type=Path, default=ROOT / "site-dist")
    output = parser.parse_args().output
    raw, previous_counts, final_counts = capture_demo()
    bulletin = json.loads(raw)
    if not bulletin["ready"] or bulletin["counts"] != {"new": 1, "revised": 1}:
        raise RuntimeError("The synthetic example must show one new record and one revision.")
    section = Template((HERE / "bulletin.html").read_text(encoding="utf-8"))
    page = Template((HERE / "index.html").read_text(encoding="utf-8"))
    sections = [
        render_section(section, bulletin, previous_counts, final_counts, copy)
        for copy in COPY.values()
    ]
    output.mkdir(parents=True, exist_ok=True)
    (output / "index.html").write_text(page.substitute(sections="\n".join(sections)), encoding="utf-8")
    (output / "bulletin.json").write_text(raw, encoding="utf-8", newline="\n")
    for asset in ("style.css", "language.js"):
        shutil.copyfile(HERE / asset, output / asset)
    print(f"Static demo built at {output.resolve()}")


if __name__ == "__main__":
    main()
