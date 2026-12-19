import streamlit as st

from utils.interview_service import get_questions
from utils.evaluator import evaluate_interview

def show_interview():

    st.title("Mock Interview")

    if "resume_text" not in st.session_state:
        st.session_state.resume_text = ""

    if st.session_state.resume_text == "":
        st.warning("Please upload your resume first.")
        return

    if "question_list" not in st.session_state:
        st.session_state.question_list = []

    if "answers" not in st.session_state:
        st.session_state.answers = {}

    if "interview_completed" not in st.session_state:
        st.session_state.interview_completed = False

    st.write("Generate interview questions based on your uploaded resume.")

    if st.button("Generate Interview Questions", use_container_width=True):

        with st.spinner("Generating Interview Questions..."):

            st.session_state.question_list = get_questions(
                st.session_state.resume_text
            )

            st.session_state.answers = {}
            st.session_state.interview_completed = False

    if len(st.session_state.question_list) == 0:
        return
    
    st.divider()

    st.subheader("Interview Questions")

    total_questions = len(st.session_state.question_list)

    for i, question in enumerate(st.session_state.question_list):

        st.markdown(f"### Question {i+1}")

        st.info(question)

        answer = st.text_area(
            label=f"Your Answer {i+1}",
            value=st.session_state.answers.get(i, ""),
            height=150,
            key=f"answer_{i}"
        )

        st.session_state.answers[i] = answer

        st.write("")
        st.divider()

    answered = len([
        a for a in st.session_state.answers.values()
        if a.strip()
    ])

    st.info(f"Answered {answered} / {total_questions} Questions")

    finish = st.button(
        "Finish Interview",
        use_container_width=True,
        type="primary"
    )

    if finish:

        if answered != total_questions:

            st.warning(
                "Please answer all questions before finishing the interview."
            )

        else:

            questions = st.session_state.question_list

            answers = [
                st.session_state.answers[i]
                for i in range(total_questions)
            ]

            with st.spinner("Evaluating your complete interview..."):

                result = evaluate_interview(
                    questions,
                    answers
                )

            st.session_state.interview_result = result
            st.session_state.interview_completed = True

            st.success("Interview Completed Successfully!")