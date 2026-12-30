import io
import unittest

import pandas as pd

from src.data_loader import DataLoader


class TestDataLoader(unittest.TestCase):

    def setUp(self):
        self.loader = DataLoader()

    def test_load_csv(self):
        source = io.StringIO("name,age\nAlice,25\nBob,30")
        df = self.loader.load_csv(source)

        self.assertEqual(df.shape, (2, 2))

    def test_empty_csv(self):
        with self.assertRaises(ValueError):
            self.loader.load_csv(io.StringIO(""))

    def test_headers_only(self):
        with self.assertRaises(ValueError):
            self.loader.load_csv(io.StringIO("name,age\n"))

    def test_missing_file(self):
        with self.assertRaises(FileNotFoundError):
            self.loader.load_csv("nonexistent.csv")

    def test_invalid_dataframe(self):
        with self.assertRaises(TypeError):
            self.loader.validate("invalid")

    def test_empty_dataframe(self):
        with self.assertRaises(ValueError):
            self.loader.validate(pd.DataFrame())

    def test_dataset_info(self):
        df = pd.DataFrame({
            "name": ["Alice", "Bob"],
            "age": [25, 30]
        })

        info = self.loader.get_info(df)

        self.assertEqual(info["rows"], 2)
        self.assertEqual(info["columns"], 2)
        self.assertEqual(info["numeric_columns"], ["age"])
        self.assertEqual(info["categorical_columns"], ["name"])

    def test_missing_values(self):
        df = pd.DataFrame({"age": [25, None]})

        self.assertEqual(
            self.loader.get_info(df)["missing_values"], 1
        )

    def test_duplicate_rows(self):
        df = pd.DataFrame({"age": [25, 25]})

        self.assertEqual(
            self.loader.get_info(df)["duplicate_rows"], 1
        )


if __name__ == "__main__":
    unittest.main()