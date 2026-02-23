import streamlit as st
from src.features.explain import explain_topic
from src.features.summarize import summarize_notes
from src.features.quiz import generate_quiz
from src.features.flashcards import generate_flashcards

def show_layout():
    tab1, tab2, tab3, tab4 = st.tabs([
        "📖 Explain",
        "📝 Summarize",
        "❓ Quiz",
        "🧠 Flashcards"
    ])

    with tab1:
        explain_topic()

    with tab2:
        summarize_notes()

    with tab3:
        generate_quiz()

    with tab4:
        generate_flashcards()
