import unittest

import pandas as pd

from src.filters import DataFilter


class TestDataFilter(unittest.TestCase):

    def setUp(self):
        self.df = pd.DataFrame({
            "product": ["Laptop", "Mouse", "Monitor", "Mouse"],
            "category": ["Electronics", "Accessories",
                         "Electronics", "Accessories"],
            "price": [1200, 30, 300, 30]
        })

        self.filters = DataFilter(self.df)

    def test_category_filter(self):
        result = self.filters.filter_category(
            "category", ["Electronics"]
        ).get_data()

        self.assertEqual(len(result), 2)

    def test_numeric_minimum(self):
        result = self.filters.filter_numeric(
            "price", minimum=100
        ).get_data()

        self.assertEqual(len(result), 2)

    def test_numeric_maximum(self):
        result = self.filters.filter_numeric(
            "price", maximum=100
        ).get_data()

        self.assertEqual(len(result), 2)

    def test_numeric_range(self):
        result = self.filters.filter_numeric(
            "price", minimum=100, maximum=500
        ).get_data()

        self.assertEqual(len(result), 1)

    def test_text_search(self):
        result = self.filters.filter_text(
            "product", "mouse"
        ).get_data()

        self.assertEqual(len(result), 2)

    def test_combined_filters(self):
        result = (
            self.filters
            .filter_category("category", ["Electronics"])
            .filter_numeric("price", minimum=500)
            .get_data()
        )

        self.assertEqual(len(result), 1)

    def test_remove_duplicates(self):
        result = self.filters.remove_duplicates().get_data()

        self.assertEqual(len(result), 3)

    def test_remove_missing(self):
        df = pd.DataFrame({"value": [1, None, 3]})

        result = DataFilter(df).remove_missing().get_data()

        self.assertEqual(len(result), 2)

    def test_reset(self):
        self.filters.filter_numeric("price", minimum=500)
        self.filters.reset()

        self.assertEqual(len(self.filters.get_data()), 4)

    def test_filter_summary(self):
        self.filters.filter_numeric("price", minimum=100)

        summary = self.filters.get_summary()

        self.assertEqual(summary["removed_rows"], 2)
        self.assertEqual(summary["retained_percentage"], 50.0)

    def test_invalid_column(self):
        with self.assertRaises(ValueError):
            self.filters.filter_text("unknown", "test")

    def test_invalid_numeric_range(self):
        with self.assertRaises(ValueError):
            self.filters.filter_numeric("price", 500, 100)

    def test_date_filter(self):
        df = pd.DataFrame({
            "date": ["2026-01-01", "2026-01-02", "2026-01-03"]
        })

        result = DataFilter(df).filter_date(
            "date", "2026-01-02", "2026-01-03"
        ).get_data()

        self.assertEqual(len(result), 2)

    def test_empty_result(self):
        result = self.filters.filter_numeric(
            "price", minimum=10000
        ).get_data()

        self.assertTrue(result.empty)


if __name__ == "__main__":
    unittest.main()