import os
os.environ["HF_HOME"] = "./model_cache"

import streamlit as st
from transformers import pipeline

st.title("Text Summarizer")

summarizer = pipeline("summarization", model="facebook/bart-large-cnn")

text = st.text_area("Enter text")

if st.button("Summarize"):
    result = summarizer(text)
    st.write(result[0]["summary_text"])