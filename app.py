import streamlit as st

from src.data_loader import DataLoader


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

    except (ValueError, TypeError, OSError) as exc:
        st.error(str(exc))