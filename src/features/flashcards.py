import streamlit as st
from src.models.gemini_model import load_gemini

def generate_flashcards():
    st.markdown("## 🧠 Flashcards Generator")

    model = load_gemini()

    topic = st.text_input("🔎 Enter topic for flashcards")

    if st.button("✨ Generate Flashcards", use_container_width=True):

        if not topic.strip():
            st.warning("Please enter a topic.")
            return

        prompt = f"""
Create 5 flashcards on: {topic}

Format strictly in Markdown like:

### ❓ Question 1
Answer here

### ❓ Question 2
Answer here

Keep answers clear and concise.
"""

        with st.spinner("🧠 Generating flashcards..."):
            response = model.generate_content(prompt)

        result = response.text

        st.markdown("---")

        with st.expander("📚 View Flashcards", expanded=True):
            st.markdown(result)

        st.markdown("---")

        st.code(result, language="markdown")