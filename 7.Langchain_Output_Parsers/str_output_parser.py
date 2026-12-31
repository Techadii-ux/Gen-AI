from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate

load_dotenv()

llm = ChatGoogleGenerativeAI(model='gemini-3.5-flash-lite')

# 1st template
template1 = PromptTemplate(
    template= "Write a detailed report on {topic}",
    input_variables=['topic']
)

# 2nd template -> Summary

template2 = PromptTemplate(
    template="Write a 5 line summary on the following text ./n {text}",
    input_variables=['text']
)

prompt1 = template1.invoke({"topic":"Black Hole"})

result = llm.invoke(prompt1)

prompt2 = template2.invoke({"text":result.content})

result1 = llm.invoke(prompt2)

print(result1.content[0]['text'])