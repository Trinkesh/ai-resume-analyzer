import streamlit as st

from utils.pdf_reader import extract_text
from utils.analyzer import analyze_resume

st.title("AI Resume Analyzer")

uploaded_file = st.file_uploader(
    "Upload Resume",
    type=["pdf"]
)

if uploaded_file:

    st.success("Resume Uploaded")

    text = extract_text(uploaded_file)

    if st.button("Analyze Resume"):

        with st.spinner("Analyzing Resume..."):

            result = analyze_resume(text)

        st.write(result)