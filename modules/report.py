import os
import streamlit as st

from utils.report_generator import generate_report


def show_report():

    st.title("📄 Interview Report")

    st.divider()

    if "interview_result" not in st.session_state:
        st.warning("Complete the interview first.")
        return

    if st.session_state.interview_result is None:
        st.warning("Complete the interview first.")
        return

    result = st.session_state.interview_result

    # ==============================
    # Candidate Information
    # ==============================

    st.subheader("Candidate Information")

    col1, col2 = st.columns(2)

    with col1:

        st.write(
            f"**Name:** {st.session_state.get('candidate_name','Not Found')}"
        )

        st.write(
            f"**Email:** {st.session_state.get('candidate_email','Not Found')}"
        )

        st.write(
            f"**Phone:** {st.session_state.get('candidate_phone','Not Found')}"
        )

    with col2:

        st.write(
            f"**Target Role:** {st.session_state.get('target_role','Not Provided')}"
        )

        st.write(
            f"**Resume:** {st.session_state.get('resume_file','Not Uploaded')}"
        )

    st.divider()

    # ==============================
    # Interview Summary
    # ==============================

    st.subheader("Interview Summary")

    c1, c2, c3, c4 = st.columns(4)

    with c1:
        st.metric("Overall", f"{result['overall_score']}%")

    with c2:
        st.metric("Technical", f"{result['technical_score']}%")

    with c3:
        st.metric("Communication", f"{result['communication_score']}%")

    with c4:
        st.metric("Confidence", f"{result['confidence_score']}%")

    st.divider()

    # ==============================
    # Generate PDF
    # ==============================

    if st.button(
        "📄 Generate PDF Report",
        use_container_width=True
    ):

        filename = generate_report(

            candidate_name=st.session_state.get(
                "candidate_name",
                ""
            ),

            candidate_email=st.session_state.get(
                "candidate_email",
                ""
            ),

            target_role=st.session_state.get(
                "target_role",
                ""
            ),

            resume_file=st.session_state.get(
                "resume_file",
                ""
            ),

            stats=st.session_state.get(
                "stats",
                {}
            ),

            result=result
        )

        st.session_state.pdf_file = filename

        st.success("PDF Report Generated Successfully!")

    # ==============================
    # Download Button
    # ==============================

    if (
        "pdf_file" in st.session_state
        and os.path.exists(st.session_state.pdf_file)
    ):

        with open(
            st.session_state.pdf_file,
            "rb"
        ) as pdf:

            st.download_button(

                label="⬇ Download AI Interview Report",

                data=pdf.read(),

                file_name="AI_Interview_Report.pdf",

                mime="application/pdf",

                use_container_width=True
            )