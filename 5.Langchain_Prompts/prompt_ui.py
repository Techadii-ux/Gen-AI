from langchain_groq import ChatGroq
from dotenv import load_dotenv
import streamlit as st

load_dotenv()

model = ChatGroq(model='openai/gpt-oss-120b')

st.header("Research Tools")

user_input = st.text_input("Enter your prompt")

if st.button("Summerize"):
    result = model.invoke(user_input)
    st.write(result.content)