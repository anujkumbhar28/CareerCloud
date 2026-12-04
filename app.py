
import streamlit as st

st.set_page_config(
    page_title="CareerCloud",
    page_icon="☁️",
    layout="wide"
)

st.title("☁️ CareerCloud")
st.subheader("Smart Job & Career Intelligence System")

st.write(
    "Your smart platform for job opportunities "
    "and career development."
)

st.sidebar.title("CareerCloud")
st.sidebar.write("Welcome to CareerCloud!")

st.divider()

st.header("📊 Career Dashboard")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Total Jobs", "0")

with col2:
    st.metric("Resume Uploaded", "0")

with col3:
    st.metric("Skills Analyzed", "0")

st.divider()

st.header("🚀 Our Features")

col1, col2 = st.columns(2)

with col1:
    st.info("👤 Student Profile")
    st.info("📄 Resume Upload")

with col2:
    st.info("💼 Job Listings")
    st.info("🎯 Skill Gap Analysis")

st.success("Welcome! CareerCloud is running successfully.")

st.caption("MSc IT | Cloud Computing Mini Project")
