import streamlit as st
import pandas as pd
import joblib
import os
import matplotlib.pyplot as plt

from auth import check_login
check_login()

st.title("🧑‍💼 Admin Final Report")

df = pd.read_csv("data/student_performance_dataset.csv")
model = joblib.load("models/student_model.pkl")

history_file = "reports/prediction_history.csv"

st.subheader("Real-Time System Statistics")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Students", len(df))
col2.metric("Total Departments", df["Department"].nunique())
col3.metric("At-Risk Students", len(df[df["RiskLevel"] == "At Risk"]))
col4.metric("Model Features", len(model.feature_importances_))

st.subheader("Prediction History")

if os.path.exists(history_file):
    history_df = pd.read_csv(history_file)
    st.dataframe(history_df)

    csv = history_df.to_csv(index=False).encode("utf-8")

    st.download_button(
        label="Download Prediction History",
        data=csv,
        file_name="prediction_history_report.csv",
        mime="text/csv"
    )
else:
    st.info("No prediction history found yet. Run a prediction first.")

st.subheader("Risk Level Chart")

risk_counts = df["RiskLevel"].value_counts()

fig, ax = plt.subplots()
ax.bar(risk_counts.index, risk_counts.values)
ax.set_xlabel("Risk Level")
ax.set_ylabel("Number of Students")
ax.set_title("Overall Student Risk Distribution")
st.pyplot(fig)

st.subheader("Average Performance Indicators by Risk Level")

avg_data = df.groupby("RiskLevel")[
    [
        "AttendancePercent",
        "FirstTestScore",
        "LMSLogins",
        "AssignmentsSubmitted",
        "StudyHoursPerWeek",
        "PreviousGPA"
    ]
].mean()

st.dataframe(avg_data)

st.subheader("Explainable AI: Feature Importance")

feature_names = [
    "Gender",
    "Age",
    "Department",
    "AttendancePercent",
    "FirstTestScore",
    "LMSLogins",
    "AssignmentsSubmitted",
    "StudyHoursPerWeek",
    "ForumPosts",
    "PreviousGPA",
    "InternetAccess",
    "Scholarship"
]

importance_df = pd.DataFrame({
    "Feature": feature_names,
    "Importance": model.feature_importances_
}).sort_values(by="Importance", ascending=False)

st.dataframe(importance_df)

fig2, ax2 = plt.subplots(figsize=(8, 5))
ax2.barh(importance_df["Feature"], importance_df["Importance"])
ax2.set_xlabel("Importance Score")
ax2.set_ylabel("Feature")
ax2.set_title("Model Feature Importance")
ax2.invert_yaxis()
st.pyplot(fig2)
