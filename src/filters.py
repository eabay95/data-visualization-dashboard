import pandas as pd


class DataFilter:

    def __init__(self, df: pd.DataFrame):
        self.original = df.copy()
        self.df = df.copy()

    def _validate_column(self, column):
        if column not in self.df.columns:
            raise ValueError(f"Unknown column: {column}")

    def filter_category(self, column, values):
        self._validate_column(column)

        self.df = self.df[self.df[column].isin(values)]
        return self

    def filter_numeric(self, column, minimum=None, maximum=None):
        self._validate_column(column)

        if not pd.api.types.is_numeric_dtype(self.df[column]):
            raise ValueError("Column must be numeric")

        if (
            minimum is not None
            and maximum is not None
            and minimum > maximum
        ):
            raise ValueError("Minimum cannot exceed maximum")

        if minimum is not None:
            self.df = self.df[self.df[column] >= minimum]

        if maximum is not None:
            self.df = self.df[self.df[column] <= maximum]

        return self

    def filter_text(self, column, query):
        self._validate_column(column)

        mask = self.df[column].astype("string").str.contains(
            query,
            case=False,
            regex=False,
            na=False
        )

        self.df = self.df[mask]
        return self

    def filter_date(self, column, start=None, end=None):
        self._validate_column(column)

        dates = pd.to_datetime(
            self.df[column], errors="coerce"
        )

        start_date = pd.Timestamp(start) if start is not None else None
        end_date = pd.Timestamp(end) if end is not None else None

        if start_date is not None and end_date is not None:
            if start_date > end_date:
                raise ValueError("Start date cannot exceed end date")

        mask = dates.notna()

        if start_date is not None:
            mask &= dates >= start_date

        if end_date is not None:
            mask &= dates <= end_date

        self.df = self.df[mask]
        return self

    def remove_missing(self, columns=None):
        if columns is not None:
            for column in columns:
                self._validate_column(column)

        self.df = self.df.dropna(subset=columns)
        return self

    def remove_duplicates(self):
        self.df = self.df.drop_duplicates()
        return self

    def reset(self):
        self.df = self.original.copy()
        return self

    def get_data(self):
        return self.df.copy()

    def get_summary(self):
        original_count = len(self.original)
        filtered_count = len(self.df)

        return {
            "original_rows": original_count,
            "filtered_rows": filtered_count,
            "removed_rows": original_count - filtered_count,
            "retained_percentage": round(
                filtered_count / original_count * 100, 2
            ) if original_count else 0.0
        }