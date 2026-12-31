from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

llm = ChatGoogleGenerativeAI(model='gemini-3.5-flash-lite')

# 1st template -> Detailed Report

template1 = PromptTemplate(
    template= "Write a detailed report on {topic}",
    input_variables=['topic']
)

# 2nd template -> Summary

template2 = PromptTemplate(
    template="Write a 5 line summary on the following text ./n {text}",
    input_variables=['text']
)

parser = StrOutputParser()

chain = template1 | llm | parser | template2 | llm | parser

result = chain.invoke({"topic":"Balck Hole"})

print(result)