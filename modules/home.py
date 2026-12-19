import streamlit as st


def feature_card(icon, title, subtitle):
    with st.container(border=True):
        st.markdown(f"## {icon}")
        st.markdown(f"### {title}")
        st.caption(subtitle)


def show_home():

    # ===========================
    # HERO
    # ===========================

    st.markdown(
        """
        <div style="
        background:linear-gradient(135deg,#2563EB,#7C3AED);
        padding:40px;
        border-radius:18px;
        text-align:center;
        color:white;
        ">
            <h1>🎯 AI Interview Coach</h1>
            <h3>Ace Your Next Interview with AI</h3>
            <p>Resume Analysis • Mock Interviews • AI Feedback • Job Match</p>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.write("")
    st.write("")

    st.subheader("✨ Core Features")

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        feature_card(
            "📄",
            "Resume",
            "Upload & Analyze Resume"
        )

    with col2:
        feature_card(
            "🤖",
            "AI Analysis",
            "ATS Score & Skill Analysis"
        )

    with col3:
        feature_card(
            "🎤",
            "Interview",
            "Practice Mock Interview"
        )

    with col4:
        feature_card(
            "📊",
            "Dashboard",
            "Performance Report"
        )