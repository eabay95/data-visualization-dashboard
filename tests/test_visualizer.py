import unittest

import pandas as pd
import plotly.graph_objects as go

from src.visualizer import Visualizer


class TestVisualizer(unittest.TestCase):

    def setUp(self):
        self.df = pd.DataFrame({
            "category": ["A", "A", "B", "B"],
            "quantity": [1, 2, 3, 4],
            "revenue": [100, 200, 300, 400]
        })

        self.viz = Visualizer(self.df)

    def test_bar_chart(self):
        fig = self.viz.bar_chart("category", "revenue")

        self.assertIsInstance(fig, go.Figure)

        total = sum(sum(trace.y) for trace in fig.data)
        self.assertEqual(total, 1000)

    def test_line_chart(self):
        fig = self.viz.line_chart("quantity", "revenue")

        self.assertEqual(fig.data[0].type, "scatter")

    def test_scatter_plot(self):
        fig = self.viz.scatter_plot("quantity", "revenue")

        self.assertEqual(len(fig.data[0].x), 4)

    def test_histogram(self):
        fig = self.viz.histogram("revenue")

        self.assertEqual(fig.data[0].type, "histogram")

    def test_box_plot(self):
        fig = self.viz.box_plot("revenue")

        self.assertEqual(fig.data[0].type, "box")

    def test_pie_chart(self):
        fig = self.viz.pie_chart("category", "revenue")

        self.assertEqual(fig.data[0].type, "pie")

    def test_heatmap(self):
        fig = self.viz.correlation_heatmap()

        self.assertEqual(fig.data[0].type, "heatmap")

    def test_invalid_column(self):
        with self.assertRaises(ValueError):
            self.viz.bar_chart("unknown", "revenue")

    def test_non_numeric_column(self):
        with self.assertRaises(ValueError):
            self.viz.histogram("category")

    def test_negative_pie_values(self):
        df = pd.DataFrame({
            "category": ["A", "B"],
            "value": [10, -5]
        })

        with self.assertRaises(ValueError):
            Visualizer(df).pie_chart("category", "value")


if __name__ == "__main__":
    unittest.main()