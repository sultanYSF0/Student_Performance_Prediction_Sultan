import os
import streamlit as st
import pandas as pd
import joblib

from auth import check_login
check_login()

st.title(" Predict Student Risk Level")

# Load model and encoders
model = joblib.load("models/student_model.pkl")
label_encoders = joblib.load("models/label_encoders.pkl")

st.write("Enter early-semester student details below to predict academic risk.")

# Input form
with st.form("prediction_form"):

    col1, col2 = st.columns(2)

    with col1:
        gender = st.selectbox("Gender", ["Male", "Female"])
        age = st.number_input("Age", min_value=18, max_value=60, value=20)
        department = st.selectbox(
            "Department",
            [
                "Computer Science",
                "Business",
                "Engineering",
                "Mathematics",
                "Health Sciences",
                "Information Technology",
                "Education",
                "Economics"
            ]
        )
        attendance = st.slider("Attendance Percentage", 0, 100, 75)
        first_test = st.slider("First Test Score", 0, 100, 60)

    with col2:
        lms_logins = st.number_input("LMS Logins", min_value=0, max_value=100, value=15)
        assignments = st.number_input("Assignments Submitted", min_value=0, max_value=6, value=4)
        study_hours = st.number_input("Study Hours Per Week", min_value=0.0, max_value=50.0, value=10.0)
        forum_posts = st.number_input("Forum Posts", min_value=0, max_value=50, value=3)
        previous_gpa = st.number_input("Previous GPA", min_value=0.0, max_value=4.0, value=2.8)
        internet_access = st.selectbox("Internet Access", ["Good", "Average", "Poor"])
        scholarship = st.selectbox("Scholarship", ["Yes", "No"])

    submitted = st.form_submit_button("Predict Risk Level")

if submitted:

    input_data = pd.DataFrame({
        "Gender": [gender],
        "Age": [age],
        "Department": [department],
        "AttendancePercent": [attendance],
        "FirstTestScore": [first_test],
        "LMSLogins": [lms_logins],
        "AssignmentsSubmitted": [assignments],
        "StudyHoursPerWeek": [study_hours],
        "ForumPosts": [forum_posts],
        "PreviousGPA": [previous_gpa],
        "InternetAccess": [internet_access],
        "Scholarship": [scholarship]
    })

    # Encode categorical fields
    for col in ["Gender", "Department", "InternetAccess", "Scholarship"]:
        input_data[col] = label_encoders[col].transform(input_data[col])

    prediction = model.predict(input_data)[0]
    
    prediction_proba = model.predict_proba(input_data)[0]
    confidence = prediction_proba.max() * 100

    risk_level = label_encoders["RiskLevel"].inverse_transform([prediction])[0]
    
    # Save prediction history
    history_data = input_data.copy()

    history_data["PredictedRiskLevel"] = risk_level
    history_data["Confidence"] = round(confidence, 2)

    history_file = "reports/prediction_history.csv"

    if os.path.exists(history_file):
        existing_df = pd.read_csv(history_file)
        updated_df = pd.concat([existing_df, history_data], ignore_index=True)
        updated_df.to_csv(history_file, index=False)
    else:
        history_data.to_csv(history_file, index=False)
        
    st.metric("Prediction Confidence", f"{confidence:.2f}%")

    st.subheader("Prediction Result")

    if risk_level == "At Risk":
        st.error(f"⚠️ Predicted Risk Level: {risk_level}")
        st.markdown("""
        ### Recommended Actions
        - Schedule urgent academic advising
        - Review attendance issues
        - Provide tutoring or study support
        - Monitor the student weekly
        - Contact student support services
        """)

    elif risk_level == "Moderate":
        st.warning(f"🟡 Predicted Risk Level: {risk_level}")
        st.markdown("""
        ### Recommended Actions
        - Send a check-in message
        - Encourage assignment completion
        - Recommend study resources
        - Monitor LMS activity
        - Review performance after next test
        """)

    else:
        st.success(f"✅ Predicted Risk Level: {risk_level}")
        st.markdown("""
        ### Recommended Actions
        - Continue normal monitoring
        - Encourage consistent performance
        - Suggest enrichment activities
        - Maintain academic engagement
        """)