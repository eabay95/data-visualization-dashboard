import streamlit as st

from src.data_loader import DataLoader
from src.analyzer import DataAnalyzer
from src.visualizer import Visualizer


st.set_page_config(
    page_title="Data Visualization Dashboard",
    page_icon="📊",
    layout="wide"
)

st.title("Data Visualization Dashboard")
st.write("Upload, explore, and visualize your datasets.")

loader = DataLoader()

uploaded_file = st.file_uploader(
    "Upload a CSV dataset",
    type=["csv"]
)

if uploaded_file is not None:
    try:
        df = loader.load_csv(uploaded_file)
        info = loader.get_info(df)

        col1, col2, col3, col4 = st.columns(4)

        col1.metric("Rows", info["rows"])
        col2.metric("Columns", info["columns"])
        col3.metric("Missing Values", info["missing_values"])
        col4.metric("Duplicates", info["duplicate_rows"])

        st.subheader("Dataset Preview")
        st.dataframe(df, use_container_width=True)
        analyzer = DataAnalyzer(df)

        st.subheader("Dataset Analysis")

        tab1, tab2, tab3, tab4 = st.tabs([
            "Statistics",
            "Missing Values",
            "Correlation",
            "Data Types"
        ])

        with tab1:
            st.dataframe(analyzer.summary_statistics())

        with tab2:
            st.dataframe(analyzer.missing_values())

        with tab3:
            st.dataframe(analyzer.correlation_matrix())

        with tab4:
            st.dataframe(analyzer.data_types())

        st.subheader("Interactive Visualizations")

        viz = Visualizer(df)

        columns = df.columns.tolist()
        numeric = info["numeric_columns"]

        chart_type = st.selectbox(
            "Chart type",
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

        fig = None

        if not numeric:
            st.warning("Dataset has no numeric columns.")

        elif chart_type in ["Bar Chart", "Line Chart", "Pie Chart"]:
            x = st.selectbox("Group or X-axis", columns)
            y = st.selectbox("Value or Y-axis", numeric)

            if chart_type == "Bar Chart":
                fig = viz.bar_chart(x, y)
            elif chart_type == "Line Chart":
                fig = viz.line_chart(x, y)
            else:
                fig = viz.pie_chart(x, y)

        elif chart_type == "Scatter Plot":
            x = st.selectbox("X-axis", numeric)
            y = st.selectbox("Y-axis", numeric)

            fig = viz.scatter_plot(x, y)

        elif chart_type == "Histogram":
            column = st.selectbox("Column", numeric)
            bins = st.slider("Number of bins", 5, 100, 20)

            fig = viz.histogram(column, bins)

        elif chart_type == "Box Plot":
            column = st.selectbox("Column", numeric)

            fig = viz.box_plot(column)

        elif chart_type == "Correlation Heatmap":
            fig = viz.correlation_heatmap()

        if fig is not None:
            st.plotly_chart(fig, use_container_width=True)

    except (ValueError, TypeError, OSError) as exc:
        st.error(str(exc))