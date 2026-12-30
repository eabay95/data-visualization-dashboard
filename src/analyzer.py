import pandas as pd
import numpy as np


class DataAnalyzer:

    def __init__(self, df: pd.DataFrame):
        self.df = df.copy()

    def summary_statistics(self) -> pd.DataFrame:
        numeric = self.df.select_dtypes(include="number")

        if numeric.empty:
            return pd.DataFrame()

        return numeric.describe().T

    def missing_values(self) -> pd.DataFrame:
        counts = self.df.isna().sum()

        return pd.DataFrame({
            "missing_count": counts,
            "missing_percentage": (
                counts / len(self.df) * 100
            ).round(2)
        }).sort_values(
            "missing_count", ascending=False
        )

    def correlation_matrix(self) -> pd.DataFrame:
        numeric = self.df.select_dtypes(include="number")
        return numeric.corr()

    def value_counts(self, column: str) -> pd.Series:
        if column not in self.df.columns:
            raise ValueError(f"Unknown column: {column}")

        return self.df[column].value_counts(dropna=False)

    def unique_values(self) -> pd.Series:
        return self.df.nunique()

    def data_types(self) -> pd.Series:
        return self.df.dtypes.astype(str)

    def detect_outliers(self, column: str) -> pd.DataFrame:
        if column not in self.df.columns:
            raise ValueError(f"Unknown column: {column}")

        if not pd.api.types.is_numeric_dtype(
            self.df[column]
        ):
            raise ValueError("Column must be numeric")

        values = self.df[column]

        q1 = values.quantile(0.25)
        q3 = values.quantile(0.75)
        iqr = q3 - q1

        lower = q1 - 1.5 * iqr
        upper = q3 + 1.5 * iqr

        return self.df[
            (values < lower) | (values > upper)
        ]

    def group_summary(
        self, group_column: str, numeric_column: str
    ) -> pd.DataFrame:

        if group_column not in self.df.columns:
            raise ValueError("Invalid grouping column")

        if numeric_column not in self.df.columns:
            raise ValueError("Invalid numeric column")

        if not pd.api.types.is_numeric_dtype(
            self.df[numeric_column]
        ):
            raise ValueError("Column must be numeric")

        return (
            self.df.groupby(group_column, dropna=False)[numeric_column]
            .agg(["count", "sum", "mean", "min", "max"])
            .reset_index()
        )