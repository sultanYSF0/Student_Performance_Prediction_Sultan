import streamlit as st

st.set_page_config(
    page_title="Student Performance Prediction",
    page_icon="🎓",
    layout="wide"
)

# Simple login state
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

st.title("🎓 Student Performance Prediction System")

if not st.session_state.logged_in:
    st.subheader("Login")

    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    if st.button("Login"):
        if username == "admin" and password == "admin123":
            st.session_state.logged_in = True
            st.success("Login successful. Use the sidebar to continue.")
            st.rerun()
        else:
            st.error("Invalid username or password.")

else:
    st.success("You are logged in.")

    st.markdown("""
    ### Welcome to the Student Early-Warning System

    This system helps academic staff identify students who may need early support.

    Use the sidebar to access:

    - Dashboard
    - Predict Student
    - Student Records
    - Model Analytics
    """)

    if st.button("Logout"):
        st.session_state.logged_in = False
        st.rerun()