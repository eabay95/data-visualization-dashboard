import json

import pandas as pd
import plotly.graph_objects as go

from src.analyzer import DataAnalyzer
from src.data_loader import DataLoader


class DataExporter:

    @staticmethod
    def export_csv(df: pd.DataFrame) -> bytes:
        return df.to_csv(index=False).encode("utf-8")

    @staticmethod
    def export_json(df: pd.DataFrame) -> bytes:
        return df.to_json(
            orient="records",
            indent=2,
            date_format="iso"
        ).encode("utf-8")

    @staticmethod
    def export_statistics(df: pd.DataFrame) -> bytes:
        analyzer = DataAnalyzer(df)

        return analyzer.summary_statistics().to_csv(
            index=True
        ).encode("utf-8")

    @staticmethod
    def export_report(df: pd.DataFrame) -> bytes:
        analyzer = DataAnalyzer(df)
        loader = DataLoader()

        report = {
            "dataset_info": loader.get_info(df),
            "statistics": json.loads(
                analyzer.summary_statistics().to_json()
            ),
            "missing_values": json.loads(
                analyzer.missing_values().to_json()
            ),
            "data_types": json.loads(
                analyzer.data_types().to_json()
            ),
            "correlations": json.loads(
                analyzer.correlation_matrix().to_json()
            )
        }

        return json.dumps(
            report,
            indent=2,
            allow_nan=False
        ).encode("utf-8")

    @staticmethod
    def export_chart_html(fig: go.Figure) -> bytes:
        return fig.to_html(
            full_html=True,
            include_plotlyjs=True
        ).encode("utf-8")

    @staticmethod
    def export_chart_image(
        fig: go.Figure,
        format: str = "png"
    ) -> bytes:

        if format not in ["png", "svg", "jpeg", "pdf"]:
            raise ValueError("Unsupported image format")

        return fig.to_image(
            format=format,
            width=1200,
            height=800,
            scale=2
        )