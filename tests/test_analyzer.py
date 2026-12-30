import unittest

import pandas as pd

from src.analyzer import DataAnalyzer


class TestDataAnalyzer(unittest.TestCase):

    def setUp(self):
        self.df = pd.DataFrame({
            "category": ["A", "A", "B", "B"],
            "quantity": [1, 2, 3, 4],
            "revenue": [100, 200, 300, 400]
        })

        self.analyzer = DataAnalyzer(self.df)

    def test_summary_statistics(self):
        stats = self.analyzer.summary_statistics()

        self.assertAlmostEqual(
            stats.loc["revenue", "mean"], 250
        )

    def test_missing_values(self):
        report = self.analyzer.missing_values()

        self.assertEqual(report["missing_count"].sum(), 0)

    def test_correlation(self):
        result = self.analyzer.correlation_matrix()

        self.assertAlmostEqual(
            result.loc["quantity", "revenue"], 1.0
        )

    def test_value_counts(self):
        counts = self.analyzer.value_counts("category")

        self.assertEqual(counts["A"], 2)

    def test_invalid_column(self):
        with self.assertRaises(ValueError):
            self.analyzer.value_counts("unknown")

    def test_unique_values(self):
        self.assertEqual(
            self.analyzer.unique_values()["category"], 2
        )

    def test_data_types(self):
        types = self.analyzer.data_types()

        self.assertIn("int", types["quantity"])

    def test_group_summary(self):
        result = self.analyzer.group_summary(
            "category", "revenue"
        ).set_index("category")

        self.assertEqual(result.loc["A", "sum"], 300)
        self.assertEqual(result.loc["B", "sum"], 700)

    def test_outlier_detection(self):
        df = pd.DataFrame({
            "value": [10, 11, 12, 13, 1000]
        })

        result = DataAnalyzer(df).detect_outliers("value")

        self.assertEqual(len(result), 1)
        self.assertEqual(result.iloc[0]["value"], 1000)

    def test_no_numeric_columns(self):
        df = pd.DataFrame({"name": ["Alice", "Bob"]})

        result = DataAnalyzer(df).summary_statistics()

        self.assertTrue(result.empty)

    def test_outlier_non_numeric_column(self):
        with self.assertRaises(ValueError):
            self.analyzer.detect_outliers("category")


if __name__ == "__main__":
    unittest.main()