import streamlit as st


def show_dashboard():

    st.title("Interview Dashboard")

    st.divider()

    # -----------------------------
    # Check Interview
    # -----------------------------

    if "interview_result" not in st.session_state:
        st.warning("Complete the interview first.")
        return

    if st.session_state.interview_result is None:
        st.warning("Complete the interview first.")
        return

    result = st.session_state.interview_result

    # -----------------------------
    # Score Cards
    # -----------------------------

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric(
            "Overall",
            f"{result['overall_score']}%"
        )

    with col2:
        st.metric(
            "Technical",
            f"{result['technical_score']}%"
        )

    with col3:
        st.metric(
            "Communication",
            f"{result['communication_score']}%"
        )

    with col4:
        st.metric(
            "Confidence",
            f"{result['confidence_score']}%"
        )

    st.divider()

    # -----------------------------
    # Progress Bars
    # -----------------------------

    st.subheader("Performance")

    st.write("Overall Performance")
    st.progress(result["overall_score"] / 100)

    st.write("Technical Skills")
    st.progress(result["technical_score"] / 100)

    st.write("Communication")
    st.progress(result["communication_score"] / 100)

    st.write("Confidence")
    st.progress(result["confidence_score"] / 100)

    st.divider()

    # -----------------------------
    # Strengths
    # -----------------------------

    left, right = st.columns(2)

    with left:

        st.subheader("Strengths")

        for item in result["strengths"]:
            st.success(item)

    with right:

        st.subheader("Weaknesses")

        for item in result["weaknesses"]:
            st.error(item)

    st.divider()

    # -----------------------------
    # Recommendations
    # -----------------------------

    st.subheader("Recommendations")

    for item in result["recommendations"]:
        st.info(item)