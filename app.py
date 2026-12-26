"""Medical Simple Agent — Streamlit entry point."""
import streamlit as st

from src.medical_agent import assess

st.set_page_config(page_title="Medical Simple Agent", page_icon="🩺", layout="centered")
st.title("🩺 Medical Simple Agent")
st.caption("General health information only — not medical advice.")

question = st.text_area("Ask a health question")
if st.button("Ask") and question.strip():
    result = assess(question)
    (st.error if result["urgent"] else st.info)(result["response"])
    st.warning(result["disclaimer"])
