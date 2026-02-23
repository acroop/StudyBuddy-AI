import streamlit as st
from src.models.gemini_model import load_gemini
import re

def generate_quiz():
    st.markdown("## ❓ Interactive Quiz Generator")

    model = load_gemini()

    topic = st.text_input("🎯 Enter topic for quiz")

    if st.button("✨ Generate Quiz", use_container_width=True):

        if not topic.strip():
            st.warning("Please enter a topic.")
            return

        prompt = f"""
Generate 5 multiple choice questions on {topic}.

Format STRICTLY like this:

Q1: Question text
A) Option
B) Option
C) Option
D) Option
Answer: A

Repeat same format for all 5.
"""

        with st.spinner("🧠 Creating interactive quiz..."):
            response = model.generate_content(prompt)

        quiz_text = response.text

        st.session_state["quiz_data"] = quiz_text


    # ----------------------------
    # Render Quiz If Exists
    # ----------------------------

    if "quiz_data" in st.session_state:

        quiz_text = st.session_state["quiz_data"]

        questions = re.split(r"\n(?=Q\d+:)", quiz_text)

        score = 0

        for i, q in enumerate(questions):

            lines = q.strip().split("\n")

            question = lines[0]
            options = lines[1:5]
            answer_line = lines[5]

            correct_answer = answer_line.split(":")[1].strip()

            st.markdown(f"### {question}")

            selected = st.radio(
                "Select an option:",
                options,
                key=f"question_{i}"
            )

            if st.button(f"Check Answer {i+1}", key=f"check_{i}"):

                if selected.startswith(correct_answer):
                    st.success("✅ Correct!")
                    score += 1
                else:
                    st.error(f"❌ Incorrect! Correct answer is {correct_answer}")

        st.markdown("---")