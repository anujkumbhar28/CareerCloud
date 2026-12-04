
import streamlit as st
import os
import uuid
from dotenv import load_dotenv
from supabase import create_client

# Load environment variables
load_dotenv()

try:
    url = st.secrets["SUPABASE_URL"]
    key = st.secrets["SUPABASE_KEY"]
except Exception:
    url = os.getenv("SUPABASE_URL")
    key = os.getenv("SUPABASE_KEY")

# Page Configuration
st.set_page_config(
    page_title="CareerCloud",
    page_icon="☁️",
    layout="wide"
)

st.title("☁️ CareerCloud")
st.subheader("Cloud-Based Smart Job & Career Intelligence System")

# Supabase Connection
if not url or not key:
    st.error("Supabase credentials missing. Check .env file.")
    st.stop()

try:
    supabase = create_client(url, key)
    st.sidebar.success("Cloud Database Connected")

except Exception as e:
    st.error(f"Database Connection Error: {e}")
    st.stop()

# Sidebar Menu
menu = st.sidebar.selectbox(
    "Navigation",
    [
        "Home",
        "Job Listings",
        "Student Profile",
        "Resume Upload",
        "Skill Gap Analysis"
    ]
)

# HOME DASHBOARD
if menu == "Home":

    st.header("Welcome to CareerCloud")

    st.write(
        "Your smart platform for job opportunities "
        "and career development."
    )

    col1, col2, col3 = st.columns(3)

    col1.metric("Platform", "Active")
    col2.metric("Cloud Database", "Connected")
    col3.metric("Cloud Storage", "Ready")

    st.info(
        "Explore job opportunities, manage your profile "
        "and identify skills required for your career."
    )

# JOB LISTINGS
elif menu == "Job Listings":

    st.header("Available Job Opportunities")

    try:
        response = (
            supabase.table("jobs")
            .select("*")
            .execute()
        )

        jobs = response.data

        st.success(f"Total Available Jobs: {len(jobs)}")

        if jobs:

            for job in jobs:

                with st.container(border=True):

                    st.subheader(job["title"])

                    st.write("**Company:**", job["company"])
                    st.write("**Location:**", job["location"])
                    st.write("**Job Type:**", job["job_type"])
                    st.write(
                        "**Required Skills:**",
                        job["required_skills"]
                    )
                    st.write(
                        "**Description:**",
                        job["description"]
                    )

        else:
            st.warning("No jobs available currently.")

    except Exception as e:
        st.error(f"Unable to load jobs: {e}")

# STUDENT PROFILE
elif menu == "Student Profile":

    st.header("Student Profile")

    name = st.text_input("Full Name")
    email = st.text_input("Email")
    education = st.text_input("Education")
    skills = st.text_area("Skills")

    if st.button("Save Profile"):

        if not name.strip() or not email.strip():

            st.warning("Please enter your name and email.")

        else:

            try:

                profile_data = {
                    "id": str(uuid.uuid4()),
                    "full_name": name.strip(),
                    "email": email.strip(),
                    "education": education.strip(),
                    "skills": skills.strip()
                }

                supabase.table("profiles").insert(
                    profile_data
                ).execute()

                st.success("Profile saved successfully!")
                st.balloons()

            except Exception as e:

                st.error(f"Profile Saving Failed: {e}")

# RESUME UPLOAD
elif menu == "Resume Upload":

    st.header("Resume Upload")

    st.write(
        "Upload your resume securely to "
        "CareerCloud Cloud Storage."
    )

    uploaded_file = st.file_uploader(
        "Choose your Resume (PDF)",
        type=["pdf"]
    )

    if uploaded_file:

        st.write("**File Name:**", uploaded_file.name)

        st.write(
            "**File Size:**",
            round(uploaded_file.size / 1024, 2),
            "KB"
        )

        if uploaded_file.size > 5 * 1024 * 1024:

            st.error("File size must be below 5 MB.")

        elif st.button("Upload to Cloud Storage"):

            try:

                file_bytes = uploaded_file.getvalue()

                safe_name = uploaded_file.name.replace(
                    " ", "_"
                )

                file_path = (
                    str(uuid.uuid4()) + "_" + safe_name
                )

                supabase.storage.from_("resumes").upload(
                    path=file_path,
                    file=file_bytes,
                    file_options={
                        "content-type": "application/pdf",
                        "upsert": "false"
                    }
                )

                st.success(
                    "Resume uploaded to Supabase Cloud Storage!"
                )

                st.write("**Storage Path:**", file_path)

            except Exception as e:

                st.error(f"Resume Upload Failed: {e}")

# SKILL GAP ANALYSIS
elif menu == "Skill Gap Analysis":

    st.header("Skill Gap Analysis")

    st.write(
        "Enter your current skills to identify "
        "skills you need to improve."
    )

    skills = st.text_input(
        "Enter skills separated by commas",
        placeholder="Python, SQL, Excel"
    )

    required_skills = [
        "Python",
        "SQL",
        "Pandas",
        "Machine Learning"
    ]

    if st.button("Analyze Skills"):

        if not skills.strip():

            st.warning("Please enter your skills.")

        else:

            user_skills = [
                s.strip().lower()
                for s in skills.split(",")
            ]

            missing = [
                s for s in required_skills
                if s.lower() not in user_skills
            ]

            st.write(
                "**Required Skills:**",
                ", ".join(required_skills)
            )

            if missing:

                st.warning(
                    "Skills to Improve: "
                    + ", ".join(missing)
                )

            else:

                st.success(
                    "Great! You have all required skills."
                )

# FOOTER
st.divider()

st.caption(
    "CareerCloud | Cloud-Based Smart Job & Career Intelligence System"
)
