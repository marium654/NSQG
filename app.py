# app.py

import streamlit as st
from agent import pdf_utils, agent_core

st.set_page_config(layout="wide")

def initialize_session_state():
    """Initializes session state variables."""
    if "pdf_text" not in st.session_state:
        st.session_state.pdf_text = None
    if "summary" not in st.session_state:
        st.session_state.summary = None
    if "quiz" not in st.session_state:
        st.session_state.quiz = None
    if "answers" not in st.session_state:
        st.session_state.answers = {}
    if "quiz_submitted" not in st.session_state:
        st.session_state.quiz_submitted = False

def handle_pdf_upload(uploaded_file):
    """Handles the PDF upload and text extraction."""
    if uploaded_file:
        with st.spinner("Extracting text from PDF..."):
            text = pdf_utils.extract_text_from_pdf(uploaded_file)
            if text.startswith("Error:"):
                st.error(text)
                st.session_state.pdf_text = None
            else:
                st.session_state.pdf_text = text
                # Reset summary and quiz if a new PDF is uploaded
                st.session_state.summary = None
                st.session_state.quiz = None
                st.session_state.answers = {}
                st.session_state.quiz_submitted = False

def display_quiz():
    """Displays the quiz questions and options."""
    quiz_data = st.session_state.quiz
    if "questions" in quiz_data:
        for i, q in enumerate(quiz_data["questions"]):
            st.subheader(f"Question {i+1}: {q['question']}")
            if quiz_data["type"] == "mcq" and "options" in q:
                st.session_state.answers[i] = st.radio(
                    "Your answer:", q["options"], key=f"q_{i}"
                )
            elif quiz_data["type"] == "mixed":
                # Placeholder for mixed type questions (e.g., text input)
                st.session_state.answers[i] = st.text_input(
                    "Your answer:", key=f"q_{i}"
                )

def display_results():
    """Displays the quiz results and explanations."""
    st.header("Quiz Results")
    score = 0
    quiz_data = st.session_state.quiz
    for i, q in enumerate(quiz_data["questions"]):
        correct_answer = q.get("correct_option")
        user_answer = st.session_state.answers.get(i)
        
        is_correct = user_answer == correct_answer
        if is_correct:
            score += 1
        
        st.subheader(f"Question {i+1}: {q['question']}")
        st.write(f"Your answer: {user_answer}")
        st.write(f"Correct answer: {correct_answer}")
        
        if is_correct:
            st.success("Correct!")
        else:
            st.error("Incorrect.")
        
        with st.expander("Explanation"):
            st.write(q.get("explanation", "No explanation provided."))
            
    st.success(f"Your final score: {score}/{len(quiz_data['questions'])}")

def main():
    """Main function to run the Streamlit app."""
    st.title("PDF Summarizer & Quiz Generator")
    initialize_session_state()

    with st.sidebar:
        st.header("1. Upload PDF")
        uploaded_file = st.file_uploader(
            "Choose a PDF file", type="pdf"
        )
        
        handle_pdf_upload(uploaded_file)

        if st.session_state.pdf_text:
            st.header("2. Generate Content")
            if st.button("Summarize PDF"):
                with st.spinner("Summarizing..."):
                    summary = agent_core.summarize_pdf_agent(st.session_state.pdf_text)
                    if "Error" in summary:
                        st.error(summary)
                    else:
                        st.session_state.summary = summary
            
            st.header("3. Quiz Settings")
            quiz_type = st.selectbox("Quiz type", ["MCQ only", "Mixed"])
            num_questions = st.slider("Number of questions", 1, 20, 5)

            # Disable quiz button until summary is generated
            if st.button("Create Quiz", disabled=not st.session_state.summary):
                with st.spinner("Generating quiz..."):
                    quiz = agent_core.generate_quiz_agent(
                        st.session_state.pdf_text, quiz_type, num_questions
                    )
                    if "error" in quiz:
                        st.error(quiz["error"])
                    else:
                        st.session_state.quiz = quiz
                        st.session_state.quiz_submitted = False
                        st.session_state.answers = {}


    col1, col2 = st.columns(2)

    with col1:
        st.header("Summary")
        if st.session_state.summary:
            st.info(st.session_state.summary)
        else:
            st.info("Click 'Summarize PDF' to see the summary here.")

    with col2:
        st.header("Quiz")
        if st.session_state.quiz:
            if not st.session_state.quiz_submitted:
                display_quiz()
                if st.button("Submit Quiz"):
                    st.session_state.quiz_submitted = True
                    st.rerun()
            else:
                display_results()
                if st.button("Retake Quiz"):
                    st.session_state.quiz_submitted = False
                    st.session_state.answers = {}
                    st.rerun()

        else:
            st.info("Create a quiz to see it here.")

if __name__ == "__main__":
    main()
