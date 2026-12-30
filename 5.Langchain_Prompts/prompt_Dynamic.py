from langchain_groq import ChatGroq
from dotenv import load_dotenv
import streamlit as st
from langchain_core.prompts import PromptTemplate

load_dotenv()

model = ChatGroq(model='openai/gpt-oss-120b')

paper_input = st.selectbox("select Research Paper Name",['Attention is all you need','BERT : Pre training of deep Bidireactional Transfomrmers',
                                                         "GPT-3 : Language Models are Few shor Learners",
                                                         "Diffusoion models Beat GANs on Image Synthesis"])

style_input = st.selectbox("select Explanation Style",['Beginner-Friendly','Technical','Code-oriented','Mathematical'])

length_input = st.selectbox("select Explanation Length",['Short(1-2 paragraph)','medium(3-5 paragraph)','Long(detailed explanation)'])

# template

template = PromptTemplate(
    template=f"""
Please summarize the research paper titled "{paper_input}" with the following specifications:
Explanation Style: {style_input}
Explanation Length: {length_input}
1. Mathematical Details:
    - Include relevant mathematical equations if present in the paper.
    - Explain the mathematical concepts using simple, intuitive code snippets where applicable.
2. Analogies:
    - Use relatable analogies to simplify complex ideas.
If certain information is not available in the paper, respond with: "Insufficient information available" instead of guessing.
Ensure the summary is clear, accurate, and aligned with the provided style and length.
"""
)


if st.button("Summerize"):
    result = model.invoke(template)
    st.write(result.content)