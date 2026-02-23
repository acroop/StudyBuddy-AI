from transformers import pipeline
import streamlit as st

@st.cache_resource
def load_model():
    generator = pipeline(
        "text2text-generation",
        model="google/flan-t5-large"
    )
    return generator
