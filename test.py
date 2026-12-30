from langchain_groq import ChatGroq
from dotenv import load_dotenv

load_dotenv()

model = ChatGroq(model='openai/gpt-oss-120b',temperature=2,max_tokens=10)

result = model.invoke("Suggest me 5 Indian name")

print(result.content)
