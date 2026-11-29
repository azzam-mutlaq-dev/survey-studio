import unittest

import numpy as np
import pandas as pd

from src.statistics import compute_column_summary, compute_summary, format_summary_text


class DescriptiveStatisticsTests(unittest.TestCase):
    def test_empty_or_missing_frames_return_no_summary(self):
        self.assertEqual(compute_summary(None), {})
        self.assertEqual(compute_summary(pd.DataFrame()), {})
        self.assertEqual(compute_column_summary(None, "score"), {})
        self.assertEqual(compute_column_summary(pd.DataFrame({"score": [1]}), "missing"), {})
        self.assertEqual(format_summary_text(None), "No numeric columns available to summarize.")

    def test_known_numeric_results_and_sample_standard_deviation(self):
        frame = pd.DataFrame({"score": [1, 2, 2, 5]})
        self.assertEqual(compute_summary(frame)["score"], {
            "mean": 2.5,
            "median": 2.0,
            "mode": 2.0,
            "min": 1.0,
            "max": 5.0,
            "std": 1.732,
        })
        self.assertEqual(compute_column_summary(frame, "score"), compute_summary(frame)["score"])

    def test_negative_values_are_kept_and_not_clipped(self):
        result = compute_column_summary(pd.DataFrame({"x": [-8, -2, 0, 4]}), "x")
        self.assertEqual((result["min"], result["max"], result["mean"]), (-8.0, 4.0, -1.5))

    def test_missing_numeric_values_are_excluded_from_each_statistic(self):
        frame = pd.DataFrame({"score": [1.0, np.nan, 3.0, None]})
        result = compute_column_summary(frame, "score")
        self.assertEqual(result, {
            "mean": 2.0,
            "median": 2.0,
            "mode": 1.0,
            "min": 1.0,
            "max": 3.0,
            "std": 1.414,
        })

    def test_all_missing_numeric_column_is_skipped(self):
        frame = pd.DataFrame({"blank": pd.Series([np.nan, None], dtype="float64"), "score": [2.0, 4.0]})
        self.assertEqual(set(compute_summary(frame)), {"score"})
        self.assertEqual(compute_column_summary(frame, "blank"), {})

    def test_outlier_is_included_without_winsorization_or_trimming(self):
        result = compute_column_summary(pd.DataFrame({"x": [1, 2, 3, 1_000_000]}), "x")
        self.assertEqual(result["min"], 1.0)
        self.assertEqual(result["max"], 1_000_000.0)
        self.assertEqual(result["mean"], 250001.5)

    def test_one_numeric_value_has_zero_sample_standard_deviation(self):
        result = compute_column_summary(pd.DataFrame({"x": [7.25]}), "x")
        self.assertEqual(result["std"], 0.0)
        self.assertEqual(result["mean"], 7.25)

    def test_text_and_non_numeric_values_are_handled_explicitly(self):
        frame = pd.DataFrame({"words": ["one", "two", "three", "four"], "numeric_text": ["1", "2.5", "3", "4"],
                              "mixed": ["3", "bad", None, "-1"]})
        # The multi-column function intentionally includes numeric dtypes only.
        self.assertEqual(compute_summary(frame), {})
        self.assertEqual(compute_column_summary(frame, "words"), {})
        self.assertEqual(compute_column_summary(frame, "numeric_text")["mean"], 2.625)
        self.assertEqual(compute_column_summary(frame, "mixed"), {
            "mean": 1.0,
            "median": 1.0,
            "mode": -1.0,
            "min": -1.0,
            "max": 3.0,
            "std": 2.828,
        })

    def test_mixed_numeric_dtype_and_text_column_only_summarize_numeric_field(self):
        frame = pd.DataFrame({"number": [4, 6, 8], "text": ["x", "y", "z"]})
        summary = compute_summary(frame)
        self.assertEqual(list(summary), ["number"])
        self.assertEqual(summary["number"]["mean"], 6.0)

    def test_ties_choose_first_mode_returned_by_pandas(self):
        result = compute_column_summary(pd.DataFrame({"x": [4, 2, 4, 2]}), "x")
        self.assertEqual(result["mode"], 2.0)

    def test_large_dataset_matches_closed_form_expected_values(self):
        n = 10_000
        result = compute_column_summary(pd.DataFrame({"x": np.arange(1, n + 1)}), "x")
        self.assertEqual(result["min"], 1.0)
        self.assertEqual(result["max"], 10_000.0)
        self.assertEqual(result["mean"], 5_000.5)
        self.assertEqual(result["median"], 5_000.5)
        self.assertEqual(result["mode"], 1.0)
        self.assertEqual(result["std"], round((n * (n + 1) / 12) ** 0.5, 3))

    def test_formatted_summary_contains_columns_and_all_statistic_labels(self):
        text = format_summary_text(pd.DataFrame({"rating": [1, 3, 5]}))
        for expected in ("Column: rating", "Mean", "Median", "Mode", "Min", "Max", "Std"):
            self.assertIn(expected, text)


if __name__ == "__main__":
    unittest.main(verbosity=2)
