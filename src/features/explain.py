import streamlit as st
from src.models.gemini_model import load_gemini
from io import BytesIO
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib import colors

def explain_topic():
    st.markdown("## 📖 AI Topic Explainer")

    model = load_gemini()

    topic = st.text_input("🔎 Enter topic")

    if st.button("✨ Generate Explanation", use_container_width=True):

        if not topic.strip():
            st.warning("Please enter a topic.")
            return

        prompt = f"""
    Explain the topic: {topic}

    Format in Markdown:

    ## 📘 Definition
    ## 💡 Example
    ## 🌍 Real-World Application

    Use bold terms and clean formatting.
    """

        with st.spinner("🧠 Generating explanation..."):
            response = model.generate_content(prompt)

        result = response.text

        st.markdown("---")

        with st.expander("📖 View Explanation", expanded=True):
            st.markdown(result)

        st.markdown("---")

        # Copy Button
        st.code(result, language="markdown")

        # PDF Download
        buffer = BytesIO()
        doc = SimpleDocTemplate(buffer)
        styles = getSampleStyleSheet()
        story = []

        story.append(Paragraph(f"<b>Topic:</b> {topic}", styles["Heading2"]))
        story.append(Spacer(1, 12))
        story.append(Paragraph(result.replace("\n", "<br/>"), styles["BodyText"]))

        doc.build(story)
        buffer.seek(0)

        st.download_button(
            label="📥 Download as PDF",
            data=buffer,
            file_name=f"{topic}_explanation.pdf",
            mime="application/pdf",
            use_container_width=True
        )