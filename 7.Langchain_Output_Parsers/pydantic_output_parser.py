from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import PydanticOutputParser
from pydantic import BaseModel,Field

load_dotenv()

model = ChatGoogleGenerativeAI(model='gemini-3.5-flash-lite')

class Person(BaseModel):

    name : str = Field(description="name of the person")
    age : int = Field(gt=18,description="age of the person")
    city : str = Field(description="Name of the city where the person belongs")

parser = PydanticOutputParser(pydantic_object=Person)

template = PromptTemplate(
    template="Generate the name,age and city of a fictional {place} person \n {format_instruction}",
    input_variables=['place'],
    partial_variables={"format_instruction":parser.get_format_instructions()}


)

# ---------------------------------------------------------------------

## Without using chain

# prompt = template.invoke({'place':"India"})

# result = model.invoke(prompt)

# final_result = parser.parse(result.text)

# print(final_result)

# ------------------------------------------------------------
## using Chain

chain = template | model | parser

final_result = chain.invoke({'place':"India"})

print(final_result)