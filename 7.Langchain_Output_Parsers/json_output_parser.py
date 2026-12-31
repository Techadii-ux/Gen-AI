from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import JsonOutputParser

load_dotenv()

llm = ChatGoogleGenerativeAI(model='gemini-3.5-flash-lite')

parser = JsonOutputParser()

template = PromptTemplate(
    template="Give me the name,age and city of a fictional Person \n {format_instruction}",
    input_variables=[],
    partial_variables={'format_instruction':parser.get_format_instructions()}

)
# -----------------------------------------------------------------------

# prompt = template.format()

# result = llm.invoke(prompt)

# final_result = parser.parse(result.text)
# ---------------------------------------------------------------------

chain = template | llm | parser

final_result = chain.invoke({})

print(final_result)
print(type(final_result))