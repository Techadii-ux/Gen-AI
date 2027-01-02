from langchain_community.document_loaders import TextLoader
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv

load_dotenv()

model = ChatGoogleGenerativeAI(model='gemini-3.5-flash-lite')

parser = StrOutputParser()

loader = TextLoader(r"11.Langchain_Document_Loaders\cricket.txt",encoding='utf-8')

docs = loader.load()

prompt = PromptTemplate(
    template="Summerize the given poem {text}",
    input_variables=['text']
)

# print(type(docs))

# print(len(docs))

# print(docs[0].page_content)

# print(docs[0].metadata)

chain = prompt | model | parser

result = chain.invoke({'text':docs[0].page_content})

print(result )