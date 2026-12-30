from pathlib import Path

import pandas as pd
import streamlit as st

from src.data_loader import DataLoader
from src.analyzer import DataAnalyzer
from src.visualizer import Visualizer
from src.filters import DataFilter
from src.exporter import DataExporter

st.set_page_config(
    page_title="DataLens",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)


def load_dataset():
    st.sidebar.header("Data Source")

    source = st.sidebar.radio(
        "Select source",
        ["Sample Dataset", "Upload CSV"]
    )

    loader = DataLoader()

    if source == "Sample Dataset":
        path = Path(__file__).parent / "data" / "sample_sales.csv"
        return loader.load_csv(path)

    uploaded = st.sidebar.file_uploader(
        "Upload a CSV file",
        type=["csv"]
    )

    if uploaded is not None:
        return loader.load_csv(uploaded)

    return None


def render_filters(df):
    filters = DataFilter(df)
    st.sidebar.header("Filters")

    categorical = df.select_dtypes(
        exclude="number"
    ).columns.tolist()

    numeric = df.select_dtypes(
        include="number"
    ).columns.tolist()

    for column in categorical:
        values = df[column].dropna().unique().tolist()

        if 0 < len(values) <= 50:
            selected = st.sidebar.multiselect(
                column,
                values,
                default=values,
                key=f"category_{column}"
            )

            if selected != values:
                filters.filter_category(column, selected)

    for column in numeric:
        values = df[column].dropna()

        if values.empty:
            continue

        minimum = float(values.min())
        maximum = float(values.max())

        if minimum < maximum:
            low, high = st.sidebar.slider(
                column,
                minimum,
                maximum,
                (minimum, maximum),
                key=f"numeric_{column}"
            )

            if (low, high) != (minimum, maximum):
                filters.filter_numeric(column, low, high)

    search_column = st.sidebar.selectbox(
        "Search column",
        [None] + df.columns.tolist(),
        format_func=lambda x: "None" if x is None else str(x)
    )

    if search_column is not None:
        query = st.sidebar.text_input("Search text")

        if query:
            filters.filter_text(search_column, query)

    if st.sidebar.checkbox("Remove missing values"):
        filters.remove_missing()

    if st.sidebar.checkbox("Remove duplicates"):
        filters.remove_duplicates()

    summary = filters.get_summary()

    st.sidebar.divider()
    st.sidebar.metric("Matching rows", summary["filtered_rows"])
    st.sidebar.progress(summary["retained_percentage"] / 100)

    return filters.get_data()


def render_metrics(df):
    info = DataLoader().get_info(df)

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Rows", info["rows"])
    col2.metric("Columns", info["columns"])
    col3.metric("Missing Values", info["missing_values"])
    col4.metric("Duplicates", info["duplicate_rows"])


def render_overview(df):
    st.subheader("Dataset Overview")

    st.dataframe(
        df,
        use_container_width=True,
        height=400
    )

    analyzer = DataAnalyzer(df)

    st.subheader("Column Information")

    schema = pd.DataFrame({
        "Data Type": analyzer.data_types(),
        "Unique Values": analyzer.unique_values(),
        "Missing Values": df.isna().sum()
    })

    st.dataframe(schema, use_container_width=True)


def render_analysis(df):
    analyzer = DataAnalyzer(df)

    left, right = st.columns(2)

    with left:
        st.subheader("Summary Statistics")
        st.dataframe(
            analyzer.summary_statistics(),
            use_container_width=True
        )

    with right:
        st.subheader("Missing Values")
        st.dataframe(
            analyzer.missing_values(),
            use_container_width=True
        )

    st.subheader("Frequency Distribution")

    column = st.selectbox(
        "Select column",
        df.columns.tolist(),
        key="frequency_column"
    )

    st.dataframe(
        analyzer.value_counts(column).rename("Count"),
        use_container_width=True
    )

    st.subheader("Correlation Matrix")
    st.dataframe(
        analyzer.correlation_matrix(),
        use_container_width=True
    )


def render_visualizations(df):
    viz = Visualizer(df)

    columns = df.columns.tolist()
    numeric = df.select_dtypes(
        include="number"
    ).columns.tolist()

    if not numeric:
        st.warning("No numeric columns available.")
        return None

    chart_type = st.selectbox(
        "Visualization type",
        [
            "Bar Chart",
            "Line Chart",
            "Scatter Plot",
            "Histogram",
            "Box Plot",
            "Pie Chart",
            "Correlation Heatmap"
        ]
    )

    left, right = st.columns(2)

    if chart_type in ["Bar Chart", "Line Chart", "Pie Chart"]:
        with left:
            x = st.selectbox("Category or X-axis", columns)

        with right:
            y = st.selectbox("Value or Y-axis", numeric)

        if chart_type == "Bar Chart":
            fig = viz.bar_chart(x, y)
        elif chart_type == "Line Chart":
            fig = viz.line_chart(x, y)
        else:
            fig = viz.pie_chart(x, y)

    elif chart_type == "Scatter Plot":
        with left:
            x = st.selectbox("X-axis", numeric)

        with right:
            y = st.selectbox("Y-axis", numeric)

        fig = viz.scatter_plot(x, y)

    elif chart_type == "Histogram":
        with left:
            column = st.selectbox("Column", numeric)

        with right:
            bins = st.slider("Bins", 5, 100, 20)

        fig = viz.histogram(column, bins)

    elif chart_type == "Box Plot":
        column = st.selectbox("Column", numeric)
        fig = viz.box_plot(column)

    else:
        fig = viz.correlation_heatmap()

    fig.update_layout(
        height=500,
        margin=dict(l=30, r=30, t=60, b=30)
    )

    st.plotly_chart(fig, use_container_width=True)

    st.subheader("Export Visualization")

    left, right = st.columns(2)

    with left:
        st.download_button(
            "Download Interactive HTML",
            data=DataExporter.export_chart_html(fig),
            file_name="chart.html",
            mime="text/html",
            use_container_width=True
        )

    with right:
        image_format = st.selectbox(
            "Image format",
            ["png", "svg", "jpeg", "pdf"]
        )

        mime_types = {
            "png": "image/png",
            "svg": "image/svg+xml",
            "jpeg": "image/jpeg",
            "pdf": "application/pdf"
        }

        if st.button("Generate Chart File"):
            try:
                image = DataExporter.export_chart_image(
                    fig, image_format
                )

                st.download_button(
                    f"Download {image_format.upper()}",
                    data=image,
                    file_name=f"chart.{image_format}",
                    mime=mime_types[image_format]
                )

            except Exception as exc:
                st.error(f"Image export failed: {exc}")

    return fig

def render_exports(df):
    exporter = DataExporter()

    st.subheader("Export Dataset and Analysis")

    col1, col2 = st.columns(2)

    with col1:
        st.download_button(
            "Download Dataset (CSV)",
            data=exporter.export_csv(df),
            file_name="dataset.csv",
            mime="text/csv",
            use_container_width=True
        )

        st.download_button(
            "Download Dataset (JSON)",
            data=exporter.export_json(df),
            file_name="dataset.json",
            mime="application/json",
            use_container_width=True
        )

    with col2:
        st.download_button(
            "Download Statistics (CSV)",
            data=exporter.export_statistics(df),
            file_name="statistics.csv",
            mime="text/csv",
            use_container_width=True
        )

        st.download_button(
            "Download Analysis Report (JSON)",
            data=exporter.export_report(df),
            file_name="report.json",
            mime="application/json",
            use_container_width=True
        )

def main():
    st.title("DataLens")
    st.caption("Explore, analyze, and visualize your datasets.")

    try:
        df = load_dataset()

        if df is None:
            st.info("Upload a CSV file to get started.")
            return

        df = render_filters(df)

        if df.empty:
            st.warning("No records match your filters.")
            return

        render_metrics(df)

        overview, analysis, visualizations, exports = st.tabs([
            "Overview",
            "Analysis",
            "Visualizations",
            "Exports"
        ])

        with overview:
            render_overview(df)

        with analysis:
            render_analysis(df)

        with visualizations:
            try:
                render_visualizations(df)
            except ValueError as exc:
                st.warning(str(exc))

        with exports:
            render_exports(df)

    except (ValueError, TypeError, OSError) as exc:
        st.error(str(exc))


if __name__ == "__main__":
    main()