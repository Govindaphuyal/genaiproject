
from dotenv import load_dotenv
from langchain_mistralai import ChatMistralAI
from langchain_core.prompts import ChatPromptTemplate
from pydantic import BaseModel, Field
from typing import List,Optional
from langchain_core.output_parsers import PydanticOutputParser

load_dotenv()

# 1. Define output structure
class Student(BaseModel):
    name:str=Field(description='student  name')
    name: str = Field(description="Student name")
    age: int = Field(description="Student age")
    course: List[str] = Field(description="Student course")
    attendance:Optional[str]=Field(description="attendance")

# 2. Initialize LLM
llm = ChatMistralAI(
    model="mistral-large-latest",
    temperature=0
)

# 3. Enable structured output
parser = PydanticOutputParser(pydantic_object=Student)


prompt = ChatPromptTemplate.from_messages([
    ('system',"""
Extract movie information from the paragraph
     {format_instructions}
"""),
("human","{paragraph}")
]
)



para = input("Give your paragraph : ")

final_prompt = prompt.invoke(
    {"paragraph" : para,
     'format_instructions': parser.get_format_instructions()
     }
)

response = llm.invoke(final_prompt)
movie_data = parser.parse(response.content)

print(movie_data)
