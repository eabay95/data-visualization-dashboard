from pathlib import Path

import pandas as pd


class DataLoader:

    def load_csv(self, source) -> pd.DataFrame:
        if isinstance(source, (str, Path)):
            path = Path(source)

            if not path.exists():
                raise FileNotFoundError(path)

            if path.suffix.lower() != ".csv":
                raise ValueError("Only CSV files are supported")

        try:
            df = pd.read_csv(source)
        except pd.errors.EmptyDataError as exc:
            raise ValueError("CSV file is empty") from exc
        except pd.errors.ParserError as exc:
            raise ValueError("Invalid CSV format") from exc

        self.validate(df)
        return df

    def validate(self, df: pd.DataFrame) -> None:
        if not isinstance(df, pd.DataFrame):
            raise TypeError("Expected a pandas DataFrame")

        if df.empty:
            raise ValueError("Dataset is empty")

    def get_info(self, df: pd.DataFrame) -> dict:
        self.validate(df)

        return {
            "rows": len(df),
            "columns": len(df.columns),
            "column_names": df.columns.tolist(),
            "numeric_columns": df.select_dtypes(
                include="number"
            ).columns.tolist(),
            "categorical_columns": df.select_dtypes(
                exclude="number"
            ).columns.tolist(),
            "missing_values": int(df.isna().sum().sum()),
            "duplicate_rows": int(df.duplicated().sum()),
            "memory_bytes": int(
                df.memory_usage(deep=True).sum()
            )
        }