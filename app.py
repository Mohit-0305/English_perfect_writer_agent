import streamlit as st
from main import app

st.title("✍️ English Writer + Grammar Corrector (Gemini + LangGraph)")

user_input = st.text_area("Paste your text or type what you want to write:")

if st.button("Generate"):
    if not user_input.strip():
        st.error("Please enter something.")
    else:
        result = app.invoke({"input": user_input, "output": ""})
        st.subheader("Result")
        st.write(result["output"])