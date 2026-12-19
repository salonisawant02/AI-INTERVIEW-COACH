import streamlit as st
from utils.ui import load_css

from modules.home import show_home
from modules.resume import show_resume
from modules.analysis import show_analysis
from modules.interview import show_interview
from modules.dashboard import show_dashboard
from modules.report import show_report
from modules.job_match import show_job_match

# ============================================
# PAGE CONFIG
# ============================================

st.set_page_config(
    page_title="AI Interview Coach",
    page_icon="🎯",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ============================================
# LOAD CSS
# ============================================

st.markdown(load_css(), unsafe_allow_html=True)

# ============================================
# SESSION STATE
# ============================================

default_states = {
    "resume_text": "",
    "analysis": "",
    "questions": [],
    "stats": {},
    "resume_score": 0,
    "skills": [],
    "predicted_role": "",
    "current_question": 0,
    "interview_completed": False,
}

for key, value in default_states.items():
    if key not in st.session_state:
        st.session_state[key] = value

# ============================================
# SIDEBAR
# ============================================

with st.sidebar:

    st.image(
        "https://cdn-icons-png.flaticon.com/512/1995/1995574.png",
        width=90
    )

    st.title("🎯 AI Interview Coach")

    st.success("Ready for Interview")

    st.markdown("---")

    menu = st.radio(
        "📂 Navigation",
        [
            "🏠 Home",
            "📄 Resume",
            "🤖 AI Analysis",
            "🎤 Interview",
            "📄 Job Match",
            "📊 Dashboard",
            "📑 Report"
        ]
    )

    st.markdown("---")

    st.subheader("📈 Progress")

    progress = 0

    if st.session_state.resume_text:
        progress += 20

    if st.session_state.analysis:
        progress += 20

    if st.session_state.questions:
        progress += 20

    if st.session_state.interview_completed:
        progress += 20

    if st.session_state.stats:
        progress += 20

    st.progress(progress)

    st.write(f"**{progress}% Completed**")

    st.markdown("---")

    st.info("""
### 🚀 Version 2.0

Built With

- 🐍 Python
- 🎈 Streamlit
- 🤖 Gemini AI
- 🗄 SQLite
""")

# ============================================
# PAGES
# ============================================

if menu == "🏠 Home":
    show_home()

elif menu == "📄 Resume":
    show_resume()

elif menu == "🤖 AI Analysis":
    show_analysis()

elif menu == "🎤 Interview":
    show_interview()

elif menu == "📄 Job Match":
    show_job_match()

elif menu == "📊 Dashboard":
    show_dashboard()

elif menu == "📑 Report":
    show_report()

# ============================================
# FOOTER
# ============================================

st.markdown("---")

st.markdown(
    """
<div style='text-align:center;color:gray;font-size:14px'>
Made with ❤️ using Streamlit & Gemini AI
</div>
""",
    unsafe_allow_html=True,
)