import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

from auth import check_login
check_login() 

# Page title
st.title("📊 Student Analytics Dashboard")

# Load dataset
df = pd.read_csv("data/student_performance_dataset.csv")

# Display dataset shape
st.subheader("Dataset Information")

col1, col2 = st.columns(2)

with col1:
    st.metric("Total Students", len(df))

with col2:
    st.metric("Total Columns", len(df.columns))

# Preview dataset
st.subheader("Dataset Preview")

st.dataframe(df.head(20))

# Risk level distribution
st.subheader("Risk Level Distribution")

risk_counts = df["RiskLevel"].value_counts()

fig, ax = plt.subplots(figsize=(6, 4))

ax.bar(
    risk_counts.index,
    risk_counts.values
)

ax.set_xlabel("Risk Level")
ax.set_ylabel("Number of Students")
ax.set_title("Student Risk Categories")

st.pyplot(fig)

# Department analysis
st.subheader("Department Distribution")

dept_counts = df["Department"].value_counts().head(10)

fig2, ax2 = plt.subplots(figsize=(8, 5))

ax2.barh(
    dept_counts.index,
    dept_counts.values
)

ax2.set_xlabel("Students")
ax2.set_ylabel("Department")
ax2.set_title("Top Departments")

st.pyplot(fig2)

# Attendance statistics
st.subheader("Attendance Statistics")

st.write(df["AttendancePercent"].describe())