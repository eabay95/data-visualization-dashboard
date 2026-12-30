import io
import json
import unittest
from unittest.mock import patch

import pandas as pd
import plotly.graph_objects as go

from src.exporter import DataExporter
from src.visualizer import Visualizer


class TestDataExporter(unittest.TestCase):

    def setUp(self):
        self.df = pd.DataFrame({
            "category": ["A", "B"],
            "revenue": [100, 200]
        })

        self.exporter = DataExporter()

    def test_csv_export(self):
        content = self.exporter.export_csv(self.df)

        loaded = pd.read_csv(io.BytesIO(content))

        pd.testing.assert_frame_equal(loaded, self.df)

    def test_json_export(self):
        content = self.exporter.export_json(self.df)

        records = json.loads(content)

        self.assertEqual(len(records), 2)
        self.assertEqual(records[0]["revenue"], 100)

    def test_statistics_export(self):
        content = self.exporter.export_statistics(self.df)

        self.assertIn(b"mean", content)
        self.assertIn(b"revenue", content)

    def test_report_export(self):
        content = self.exporter.export_report(self.df)

        report = json.loads(content)

        self.assertEqual(report["dataset_info"]["rows"], 2)
        self.assertIn("statistics", report)
        self.assertIn("missing_values", report)
        self.assertIn("correlations", report)

    def test_html_export(self):
        fig = Visualizer(self.df).bar_chart(
            "category", "revenue"
        )

        content = self.exporter.export_chart_html(fig)

        self.assertIn(b"<html>", content.lower())

    @patch.object(go.Figure, "to_image")
    def test_image_export(self, mock_image):
        mock_image.return_value = b"image-data"

        fig = go.Figure()

        content = self.exporter.export_chart_image(fig)

        self.assertEqual(content, b"image-data")
        mock_image.assert_called_once()

    def test_invalid_image_format(self):
        with self.assertRaises(ValueError):
            self.exporter.export_chart_image(
                go.Figure(), format="invalid"
            )


if __name__ == "__main__":
    unittest.main()