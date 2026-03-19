import os
os.environ["HF_HOME"] = "./model_cache"

import streamlit as st
from transformers import pipeline
from pypdf import PdfReader

# ----- MODEL SETTINGS -----
MODEL_NAME = "facebook/bart-large-cnn"
MAX_LENGTH = 150
MIN_LENGTH = 40
# --------------------------

st.title("📄 Document Summarization App")

# Load model
summarizer = pipeline("summarization", model=MODEL_NAME)

# -------- TEXT INPUT OPTION --------
st.subheader("Option 1: Enter Text")

text_input = st.text_area("Enter text to summarize")

if st.button("Summarize Text"):

    if text_input.strip() == "":
        st.warning("Please enter some text")

    else:
        with st.spinner("Generating summary..."):

            summary = summarizer(
                text_input,
                max_length=MAX_LENGTH,
                min_length=MIN_LENGTH,
                do_sample=False
            )

        st.subheader("Summary")
        st.write(summary[0]["summary_text"])


# -------- PDF UPLOAD OPTION --------
st.subheader("Option 2: Upload PDF")

uploaded_file = st.file_uploader("Upload PDF file", type=["pdf"])

if uploaded_file is not None:

    reader = PdfReader(uploaded_file)

    pdf_text = ""

    for page in reader.pages:
        pdf_text += page.extract_text()

    st.subheader("PDF Content Preview")
    st.write(pdf_text[:1000])   # show first part

    if st.button("Summarize PDF"):

        with st.spinner("Generating summary..."):

            summary = summarizer(
                pdf_text,
                max_length=MAX_LENGTH,
                min_length=MIN_LENGTH,
                do_sample=False
            )

        st.subheader("PDF Summary")
        st.write(summary[0]["summary_text"])