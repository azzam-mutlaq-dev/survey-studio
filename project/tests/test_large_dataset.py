"""Integration coverage for a deterministic 100,000-row CSV workload."""
import csv
import tempfile
import unittest
from pathlib import Path

from src.processing import aggregate, load_survey_csv, overview


class LargeDatasetIntegrationTests(unittest.TestCase):
    def test_import_and_aggregation_on_100k_rows(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "synthetic-100k.csv"
            with path.open("w", encoding="utf-8", newline="") as stream:
                writer = csv.writer(stream, lineterminator="\n")
                writer.writerow(("group", "score"))
                for row in range(100_000):
                    writer.writerow((f"Group {row % 8}", row % 101))

            frame = load_survey_csv(path)
            self.assertEqual(frame.shape, (100_000, 2))
            self.assertEqual(overview(frame)["rows"], 100_000)
            grouped = aggregate(frame, "group", "score", "Mean")
            self.assertEqual(len(grouped), 8)
            self.assertTrue(grouped.between(0, 100).all())


if __name__ == "__main__":
    unittest.main(verbosity=2)
