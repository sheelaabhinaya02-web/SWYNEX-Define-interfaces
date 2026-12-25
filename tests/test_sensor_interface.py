import csv
import json
import tempfile
import unittest
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from sensor_interface import load_csv, validate_records, write_csv

class SensorInterfaceTests(unittest.TestCase):
    def test_normal_supplied_dataset(self):
        records = load_csv(ROOT / "data" / "working" / "practice-input.csv")
        self.assertEqual(len(records), 24)
        self.assertEqual(validate_records(records), [])
        out = ROOT / "data" / "working" / "validated-output.csv"
        write_csv(records, out)
        self.assertTrue(out.exists())
        self.assertEqual(len(load_csv(out)), 24)

    def test_empty_input(self):
        self.assertIn("input contains no records", validate_records([]))

    def test_constraint_violation_unsupported_sensor(self):
        bad = {
            "sample_id": "SYNTHETIC-BAD-001",
            "timestamp": "2026-01-01T08:00:00Z",
            "sensor": "humidity",
            "value": 42,
            "threshold": 60,
            "status": "open",
        }
        errors = validate_records([bad])
        self.assertTrue(any("unsupported sensor 'humidity'" in e for e in errors))

if __name__ == "__main__":
    unittest.main(verbosity=2)
