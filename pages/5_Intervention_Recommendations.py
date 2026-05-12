import streamlit as st

from auth import check_login
check_login()

st.title("🧭 Intervention Recommendations")

st.write("This page provides support actions based on the predicted student risk level.")

risk_level = st.selectbox(
    "Select Student Risk Level",
    ["At Risk", "Moderate", "On Track"]
)

st.subheader("Recommended Intervention")

if risk_level == "At Risk":
    st.error("⚠️ High Priority Support Needed")

    st.markdown("""
    Recommended actions:

    - Schedule an urgent academic advising meeting
    - Review attendance problems
    - Provide study support or tutoring
    - Contact the student support office
    - Monitor weekly progress
    """)

elif risk_level == "Moderate":
    st.warning("🟡 Monitoring Recommended")

    st.markdown("""
    Recommended actions:

    - Send a check-in message to the student
    - Encourage assignment completion
    - Recommend study resources
    - Monitor LMS activity
    - Review performance after the next assessment
    """)

else:
    st.success("✅ Student Performing Well")

    st.markdown("""
    Recommended actions:

    - Continue normal monitoring
    - Encourage consistent attendance
    - Recognize good performance
    - Suggest enrichment activities
    - Maintain academic engagement
    """)