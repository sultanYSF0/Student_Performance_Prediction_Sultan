import streamlit as st
import pandas as pd
import joblib
import matplotlib.pyplot as plt

from auth import check_login
check_login()

st.title("📈 Model Analytics & Insights")

df = pd.read_csv("data/student_performance_dataset.csv")
model = joblib.load("models/student_model.pkl")

st.subheader("Risk Level Summary")

risk_summary = df["RiskLevel"].value_counts()
st.dataframe(risk_summary)

fig, ax = plt.subplots()
ax.pie(
    risk_summary.values,
    labels=risk_summary.index,
    autopct="%1.1f%%"
)
ax.set_title("Risk Level Percentage")
st.pyplot(fig)

st.subheader("Average Indicators by Risk Level")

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

st.subheader("Feature Importance")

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