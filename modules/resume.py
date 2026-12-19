import streamlit as st
import os

from utils.resume_parser import (
    save_resume,
    extract_resume_text,
    resume_statistics,
    extract_phone
)


def show_resume():

    st.title("Resume Upload")
    st.write("Upload your resume to start AI analysis.")

    st.divider()

    # -----------------------------
    # Candidate Information
    # -----------------------------

    st.subheader("Candidate Information")

    candidate_name = st.text_input(
        "Candidate Name",
        value=st.session_state.get("candidate_name", "")
    )

    candidate_email = st.text_input(
        "Email",
        value=st.session_state.get("candidate_email", "")
    )

    target_role = st.selectbox(
        "Target Role",
        [
            "Data Analyst",
            "Data Scientist",
            "Machine Learning Engineer",
            "Business Analyst",
            "Python Developer"
        ]
    )

    st.divider()

    uploaded_file = st.file_uploader(
        "Choose Resume (PDF)",
        type=["pdf"]
    )

    if uploaded_file is None:
        return

    with st.spinner("Processing Resume..."):

        file_path = save_resume(uploaded_file)

        resume_text = extract_resume_text(file_path)

        # Use manually entered name and email.
        # Only extract the phone automatically.

        candidate_phone = extract_phone(resume_text)

        stats = resume_statistics(
            resume_text,
            file_path
        )

    # -----------------------------
    # Save Session
    # -----------------------------

    st.session_state.resume_text = resume_text
    st.session_state.stats = stats
    st.session_state.resume_file = uploaded_file.name

    st.session_state.candidate_phone = candidate_phone
    st.session_state.candidate_name = candidate_name.strip()
    st.session_state.candidate_email = candidate_email.strip()
    st.session_state.target_role = target_role

    st.success("Resume uploaded successfully.")

    st.divider()

    col1, col2 = st.columns(2)

    with col1:

        st.subheader("Resume Details")

        st.metric("File Name", uploaded_file.name)

        size = os.path.getsize(file_path) / 1024

        st.metric(
            "File Size",
            f"{size:.2f} KB"
        )

        st.metric(
            "Pages",
            stats["Pages"]
        )

    with col2:

        st.subheader("Statistics")

        st.metric(
            "Words",
            stats["Words"]
        )

        st.metric(
            "Characters",
            stats["Characters"]
        )

        st.metric(
            "Lines",
            stats["Lines"]
        )

    st.divider()

    st.subheader("Resume Preview")

    preview = resume_text

    if len(preview) > 2500:
        preview = preview[:2500] + "\n\n..."

    st.text_area(
        "",
        preview,
        height=350,
        disabled=True
    )

    st.divider()

    if st.button(
        "Analyze Resume",
        use_container_width=True
    ):

        st.session_state.analysis_ready = True

        st.success(
            "Resume is ready for AI Analysis.\n\nGo to the AI Analysis page."
        )