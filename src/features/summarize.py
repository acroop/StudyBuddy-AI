import streamlit as st
from src.models.gemini_model import load_gemini

def summarize_notes():
    st.markdown("## 📝 Smart Notes Summarizer")

    model = load_gemini()

    notes = st.text_area("📄 Paste your notes here", height=200)

    if st.button("✨ Summarize Notes", use_container_width=True):

        if not notes.strip():
            st.warning("Please paste some notes.")
            return

        prompt = f"""
Summarize the following notes into structured bullet points.

Use Markdown format:

## 🔹 Key Points
- Point 1
- Point 2
- Point 3

Keep it concise and student-friendly.

Notes:
{notes}
"""

        with st.spinner("🧠 Summarizing..."):
            response = model.generate_content(prompt)

        result = response.text

        st.markdown("---")

        with st.expander("📌 View Summary", expanded=True):
            st.markdown(result)

        st.markdown("---")

        st.code(result, language="markdown")