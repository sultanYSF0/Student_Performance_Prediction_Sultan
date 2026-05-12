import streamlit as st
import pandas as pd

from auth import check_login
check_login()

st.title("📁 Student Records")

df = pd.read_csv("data/student_performance_dataset.csv")

st.subheader("Search Student Records")

search_id = st.text_input("Enter Student ID or Student Name")

if search_id:
    result = df[
        df["StudentID"].astype(str).str.contains(search_id, case=False, na=False) |
        df["FullName"].str.contains(search_id, case=False, na=False)
    ]

    st.write(f"Search results: {len(result)}")
    st.dataframe(result)
else:
    st.info("Enter a student ID or name to search.")

st.subheader("Filter by Risk Level")

risk_filter = st.selectbox(
    "Select Risk Level",
    ["All", "At Risk", "Moderate", "On Track"]
)

if risk_filter != "All":
    filtered_df = df[df["RiskLevel"] == risk_filter]
else:
    filtered_df = df

st.dataframe(filtered_df.head(100))

csv = filtered_df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="Download Filtered Records as CSV",
    data=csv,
    file_name="filtered_student_records.csv",
    mime="text/csv"
)