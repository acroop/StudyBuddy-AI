import streamlit as st
from src.ui.layout import show_layout

st.set_page_config(
    page_title="StudyBuddy AI",
    page_icon="📚",
    layout="wide"
)

st.title("📚 StudyBuddy AI – Smart Study Assistant")

show_layout()
