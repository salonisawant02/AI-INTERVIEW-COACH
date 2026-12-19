import streamlit as st

from utils.jd_matcher import compare_resume_with_jd


def show_job_match():

    st.title("📄 Resume vs Job Description Match")

    st.divider()

    if "resume_text" not in st.session_state or not st.session_state.resume_text:
        st.warning("Please upload your resume first.")
        return

    st.subheader("Paste Job Description")

    jd = st.text_area(
        "Job Description",
        height=250,
        placeholder="Paste the complete Job Description here..."
    )

    if st.button("Analyze Match", use_container_width=True):

        if jd.strip() == "":
            st.warning("Please paste a Job Description.")
            return

        result = compare_resume_with_jd(
            st.session_state.resume_text,
            jd
        )

        st.divider()

        st.subheader("Match Score")

        st.metric(
            "Resume Match",
            f"{result['score']}%"
        )

        st.progress(result["score"] / 100)

        col1, col2 = st.columns(2)

        with col1:

            st.subheader("✅ Matching Skills")

            if result["matched"]:
                for skill in result["matched"]:
                    st.success(skill.title())
            else:
                st.info("No matching skills found.")

        with col2:

            st.subheader("❌ Missing Skills")

            if result["missing"]:
                for skill in result["missing"]:
                    st.error(skill.title())
            else:
                st.success("No missing skills!")

        st.divider()

        st.subheader("Recommendation")

        if result["score"] >= 80:

            st.success(
                "Excellent match! Your resume aligns well with the job description."
            )

        elif result["score"] >= 60:

            st.info(
                "Good match. Improve the missing skills to increase your chances."
            )

        else:

            st.warning(
                "Low match. Consider adding the missing skills and relevant projects."
            )