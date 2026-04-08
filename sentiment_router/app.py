import streamlit as st
from main import app

st.set_page_config(page_title="Sentiment Router")

st.title("💬 Sentiment-Based Query Router")

user_input = st.text_input("Enter your query:")

if st.button("Analyze"):

    if not user_input.strip():
        st.warning("Please enter something.")
    else:
        result = app.invoke({"input": user_input})

        st.subheader("Response")
        st.write(result.get("response"))

        st.subheader("Sentiment")
        st.write(result.get("sentiment"))