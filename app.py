
import streamlit as st
import pandas as pd
import numpy as np

st.set_page_config(
    page_title="AI Data Cleaning Assistant",
    page_icon="🧹",
    layout="wide"
)

st.title("🧹 AI Data Cleaning Assistant")
st.write("Upload your CSV dataset and clean it automatically.")

uploaded_file = st.file_uploader(
    "Upload CSV File",
    type=["csv"]
)

if uploaded_file is not None:

    try:
        df = pd.read_csv(uploaded_file)

        st.subheader("Original Dataset")
        st.dataframe(df, use_container_width=True)

        col1, col2, col3, col4 = st.columns(4)

        col1.metric("Total Rows", df.shape[0])
        col2.metric("Total Columns", df.shape[1])
        col3.metric("Missing Values", int(df.isnull().sum().sum()))
        col4.metric("Duplicate Rows", int(df.duplicated().sum()))

        date_column = "JoinDate" if "JoinDate" in df.columns else None

        if date_column:
            parsed_dates = pd.to_datetime(
                df[date_column], errors="coerce"
            )
            invalid_dates = int(
                (df[date_column].notna() & parsed_dates.isna()).sum()
            )
            st.metric("Invalid Dates", invalid_dates)

        if st.button("Clean Dataset", type="primary"):

            cleaned = df.drop_duplicates().copy()

            if date_column:
                cleaned[date_column] = pd.to_datetime(
                    cleaned[date_column], errors="coerce"
                )

                if cleaned[date_column].notna().any():
                    cleaned[date_column] = cleaned[date_column].fillna(
                        cleaned[date_column].mode()[0]
                    )

            outlier_report = []

            for column in ["Age", "Salary"]:

                if column in cleaned.columns:

                    cleaned[column] = pd.to_numeric(
                        cleaned[column], errors="coerce"
                    )

                    q1 = cleaned[column].quantile(0.25)
                    q3 = cleaned[column].quantile(0.75)
                    iqr = q3 - q1

                    lower = q1 - 1.5 * iqr
                    upper = q3 + 1.5 * iqr

                    outlier_count = int(
                        (
                            (cleaned[column] < lower) |
                            (cleaned[column] > upper)
                        ).sum()
                    )

                    outlier_report.append({
                        "Column": column,
                        "Outliers Detected": outlier_count
                    })

                    cleaned[column] = cleaned[column].clip(
                        lower=lower,
                        upper=upper
                    )

            for column in cleaned.select_dtypes(include="number").columns:

                if cleaned[column].isnull().any():
                    median_value = cleaned[column].median()

                    if pd.notna(median_value):
                        cleaned[column] = cleaned[column].fillna(
                            median_value
                        )

            for column in cleaned.select_dtypes(include="object").columns:

                if cleaned[column].isnull().any():
                    mode_values = cleaned[column].mode()

                    if not mode_values.empty:
                        cleaned[column] = cleaned[column].fillna(
                            mode_values[0]
                        )

            st.subheader("Outlier Detection Report")

            if outlier_report:
                st.dataframe(
                    pd.DataFrame(outlier_report),
                    use_container_width=True
                )

            st.subheader("Cleaned Dataset")
            st.dataframe(cleaned, use_container_width=True)

            st.write(
                "Remaining Missing Values:",
                int(cleaned.isnull().sum().sum())
            )

            st.write(
                "Remaining Duplicate Rows:",
                int(cleaned.duplicated().sum())
            )

            st.success("Dataset Cleaned Successfully!")

            download_data = cleaned.copy()

            if date_column:
                download_data[date_column] = (
                    download_data[date_column].dt.strftime("%Y-%m-%d")
                )

            st.download_button(
                label="Download Cleaned CSV",
                data=download_data.to_csv(index=False).encode("utf-8"),
                file_name="cleaned_data.csv",
                mime="text/csv"
            )

    except Exception as e:
        st.error(f"Error processing dataset: {e}")
