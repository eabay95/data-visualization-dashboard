import pandas as pd
import plotly.express as px


class Visualizer:

    def __init__(self, df: pd.DataFrame):
        self.df = df.copy()

    def _validate_columns(self, *columns):
        for column in columns:
            if column not in self.df.columns:
                raise ValueError(f"Unknown column: {column}")

    def _validate_numeric(self, column):
        self._validate_columns(column)

        if not pd.api.types.is_numeric_dtype(self.df[column]):
            raise ValueError(f"{column} must be numeric")

    def bar_chart(self, x, y):
        self._validate_columns(x, y)
        self._validate_numeric(y)

        grouped = (
            self.df.groupby(x, dropna=False)[y]
            .sum()
            .reset_index()
        )

        return px.bar(
            grouped,
            x=x,
            y=y,
            title=f"Total {y} by {x}",
            color=x
        )

    def line_chart(self, x, y):
        self._validate_columns(x, y)
        self._validate_numeric(y)

        return px.line(
            self.df.sort_values(x),
            x=x,
            y=y,
            title=f"{y} over {x}",
            markers=True
        )

    def scatter_plot(self, x, y):
        self._validate_numeric(x)
        self._validate_numeric(y)

        return px.scatter(
            self.df,
            x=x,
            y=y,
            title=f"{y} vs {x}"
        )

    def histogram(self, column, bins=20):
        self._validate_numeric(column)

        return px.histogram(
            self.df,
            x=column,
            nbins=bins,
            title=f"Distribution of {column}"
        )

    def box_plot(self, column):
        self._validate_numeric(column)

        return px.box(
            self.df,
            y=column,
            title=f"Box Plot of {column}"
        )

    def pie_chart(self, names, values):
        self._validate_columns(names, values)
        self._validate_numeric(values)

        if (self.df[values].dropna() < 0).any():
            raise ValueError("Pie chart values cannot be negative")

        return px.pie(
            self.df,
            names=names,
            values=values,
            title=f"{values} by {names}"
        )

    def correlation_heatmap(self):
        numeric = self.df.select_dtypes(include="number")

        if numeric.empty:
            raise ValueError("No numeric columns available")

        return px.imshow(
            numeric.corr(),
            text_auto=".2f",
            color_continuous_scale="RdBu_r",
            zmin=-1,
            zmax=1,
            title="Correlation Heatmap"
        )