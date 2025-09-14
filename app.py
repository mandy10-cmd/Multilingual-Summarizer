import streamlit as st
from pipeline import run_pipeline

st.set_page_config(page_title="🌍 Multilingual Summarizer", layout="centered")

st.title("🌍 Multilingual Summarizer + Translator")
st.markdown("Type or paste any article or text in your language. Choose output language. Done!")

input_text = st.text_area("✍️ Enter/Paste your text", height=200)
target_lang = st.selectbox("🌐 Choose output language", ["en", "hi", "fr", "es", "mr"])

if st.button("🔍 Summarize & Translate"):
    if input_text.strip() == "":
        st.warning("Please enter some text first.")
    else:
        result = run_pipeline(input_text, target_lang.lower())
        
        st.subheader("📄 Original Text")
        st.write(result["input_text"])
        
        st.subheader("🧠 Summary (Original Language)")
        st.write(result["summary"])
        
        st.subheader("🌍 Translated Summary")
        st.write(result["translated_summary"])