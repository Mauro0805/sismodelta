import json
import os
import sqlite3
import subprocess
import sys
import tempfile
import unittest
from contextlib import closing
from io import BytesIO
from pathlib import Path
from unittest.mock import patch

from bulletin import capture


ROOT = Path(__file__).resolve().parents[1]


class BulletinTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.db = Path(temporary.name) / "bulletin.sqlite"

    def cli(self, *args, code=0, language=None):
        locale_args = ["--lang", language] if language else []
        result = subprocess.run(
            [sys.executable, "bulletin.py", "--db", str(self.db), *locale_args, *args],
            cwd=ROOT,
            env={**os.environ, "PYTHONUTF8": "1"},
            encoding="utf-8",
            capture_output=True,
            timeout=20,
        )
        self.assertEqual(result.returncode, code, result.stderr)
        return result

    def ingest_demo(self):
        for snapshot in ("first", "second"):
            self.cli("ingest", f"demo/{snapshot}.geojson")

    def rows(self, statement):
        with closing(sqlite3.connect(self.db)) as db:
            return db.execute(statement).fetchall()

    def counts(self):
        return self.rows("SELECT (SELECT COUNT(*) FROM snapshot), (SELECT COUNT(*) FROM observation)")[0]

    def load_demo(self, snapshot):
        return json.loads((ROOT / "demo" / f"{snapshot}.geojson").read_bytes())

    def write_snapshot(self, payload):
        path = self.db.with_name("custom.geojson")
        path.write_text(json.dumps(payload), encoding="utf-8")
        return str(path)

    def test_capture_validates_before_writing_and_keeps_existing_file(self):
        capture_file = self.db.with_name("capture.geojson")
        invalid = self.load_demo("first")
        invalid["metadata"]["status"] = 503
        with patch("bulletin.urlopen", return_value=BytesIO(json.dumps(invalid).encode())):
            with self.assertRaisesRegex(ValueError, "metadata.status"):
                capture(capture_file)
        self.assertFalse(capture_file.exists())

        invalid["metadata"]["status"] = 200
        invalid["features"][1]["geometry"]["coordinates"] = [140, 40]
        with patch("bulletin.urlopen", return_value=BytesIO(json.dumps(invalid).encode())):
            with self.assertRaisesRegex(ValueError, "Invalid geometry"):
                capture(capture_file)
        self.assertFalse(capture_file.exists())

        source = (ROOT / "demo/first.geojson").read_bytes()
        with patch("bulletin.urlopen", return_value=BytesIO(source)), patch("builtins.print"):
            capture(capture_file)
        different = (ROOT / "demo/second.geojson").read_bytes()
        with patch("bulletin.urlopen", return_value=BytesIO(different)):
            with self.assertRaises(FileExistsError):
                capture(capture_file)
        self.assertEqual(capture_file.read_bytes(), source)

    def test_json_distinguishes_baseline_from_a_bulletin(self):
        empty = json.loads(self.cli("report", "--format", "json").stdout)
        self.assertFalse(empty["ready"])
        self.assertIsNone(empty["current_generated_at"])
        self.cli("ingest", "demo/first.geojson")
        baseline = json.loads(self.cli("report", "--format", "json").stdout)
        self.assertFalse(baseline["ready"])
        self.assertIsNone(baseline["previous_generated_at"])
        self.assertEqual(baseline["current_generated_at"], "2026-01-01T00:00:00Z")
        self.assertEqual(baseline["events"], [])

    def test_text_and_json_show_new_event_and_three_revisions(self):
        self.ingest_demo()
        text = self.cli("report").stdout
        self.assertIn("magnitude 4.8 -> 5.1, depth 12.0 km -> 18.4 km, status automatic -> reviewed", text)
        self.assertIn("Total | New 1 | Revised 1", text)
        self.assertNotIn("demo-fora-da-janela", text)
        bulletin = json.loads(self.cli("report", "--format", "json").stdout)
        self.assertTrue(bulletin["ready"])
        self.assertEqual(bulletin["schema_version"], 1)
        self.assertEqual(bulletin["counts"], {"new": 1, "revised": 1})
        new, revised = bulletin["events"]
        self.assertEqual((new["kind"], new["id"], new["changes"]), ("new", "demo-novo", {}))
        self.assertEqual((revised["kind"], revised["id"]), ("revised", "demo-revisado"))
        self.assertEqual(revised["changes"], {
            "magnitude": {"before": 4.8, "after": 5.1},
            "depth": {"before": 12.0, "after": 18.4},
            "status": {"before": "automatic", "after": "reviewed"},
        })

    def test_reprocessing_a_renamed_copy_preserves_report_and_rows(self):
        self.ingest_demo()
        before = self.cli("report", "--format", "json").stdout
        duplicate = self.db.with_name("duplicate.geojson")
        duplicate.write_bytes((ROOT / "demo/second.geojson").read_bytes())
        replay = self.cli("ingest", str(duplicate))
        self.assertIn("0 snapshots and 0 observations", replay.stdout)
        self.assertEqual(self.counts(), (2, 4))
        self.assertEqual(self.cli("report", "--format", "json").stdout, before)

    def test_reappearance_compares_against_last_observation(self):
        self.ingest_demo()
        self.assertEqual(self.rows("SELECT COUNT(*) FROM observation WHERE event_id = 'demo-fora-da-janela'"), [(1,)])
        returning = self.load_demo("first")["features"][1]
        returning["properties"]["status"] = None
        current = self.load_demo("second")
        current["metadata"]["generated"] += 60_000
        current["metadata"]["count"] += 1
        current["features"].append(returning)
        self.cli("ingest", self.write_snapshot(current))
        bulletin = json.loads(self.cli("report", "--format", "json").stdout)
        self.assertEqual(bulletin["counts"], {"new": 0, "revised": 1})
        event, = bulletin["events"]
        self.assertEqual(event["id"], "demo-fora-da-janela")
        self.assertEqual(event["changes"], {"status": {"before": "reviewed", "after": None}})

    def test_conflicting_or_invalid_snapshot_preserves_state(self):
        self.ingest_demo()
        before = self.cli("report", "--format", "json").stdout
        current = self.load_demo("second")
        current["features"][0]["properties"]["mag"] = 5.9
        collision = self.cli("ingest", self.write_snapshot(current), code=1)
        self.assertIn("later than the last import", collision.stderr)
        current["metadata"]["generated"] -= 60_000
        self.cli("ingest", self.write_snapshot(current), code=1)
        current["metadata"]["generated"] += 120_000
        current["features"][1]["id"] = current["features"][0]["id"]
        invalid = self.cli("ingest", self.write_snapshot(current), code=1)
        self.assertIn("duplicate ID", invalid.stderr)
        self.assertEqual(self.counts(), (2, 4))
        self.assertEqual(self.cli("report", "--format", "json").stdout, before)

    def test_portuguese_text_preserves_language_neutral_json(self):
        self.ingest_demo()
        english = self.cli("report").stdout
        portuguese = self.cli("report", language="pt-BR").stdout
        self.assertIn("Earthquake bulletin", english)
        self.assertIn("Boletim de terremotos", portuguese)
        self.assertIn("profundidade 12.0 km -> 18.4 km", portuguese)
        self.assertIn("Total | Novos 1 | Revisados 1", portuguese)
        self.assertIn("0 capturas e 0 observações",
                      self.cli("ingest", "demo/second.geojson", language="pt-BR").stdout)
        self.assertEqual(
            self.cli("report", "--format", "json").stdout,
            self.cli("report", "--format", "json", language="pt-BR").stdout,
        )

    def test_original_usgs_captures_remain_reproducible(self):
        self.cli("ingest", "snapshots/first.geojson")
        self.cli("ingest", "snapshots/second.geojson")
        bulletin = json.loads(self.cli("report", "--format", "json").stdout)
        self.assertTrue(bulletin["ready"])
        self.assertEqual(bulletin["counts"], {"new": 0, "revised": 0})
        self.assertEqual(self.counts(), (2, 260))


if __name__ == "__main__":
    unittest.main()
