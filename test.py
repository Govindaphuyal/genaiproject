from langchain_core.prompts import ChatPromptTemplate
from dotenv import load_dotenv
from langchain_mistralai import ChatMistralAI
from langchain_community.document_loaders import TextLoader 
loader=TextLoader("rag/notes.txt")
doc=loader.load()
print(doc[0].page_content)
llm = ChatMistralAI(
    model="mistral-large-latest",
    temperature=0
)
prompt = ChatPromptTemplate.from_messages([
    ("system", """
        You are a movie recommendation expert.

        Recommend movies based on the user's preferred genre.

        Give 5 movies with:
        - Movie name
        - Release year
        - Short description
        - IMDb rating
    """),

    ("human", "Suggest 5 movies in the {genre} genre.")
])
genre =doc[0].page_content

final_prompt = prompt.invoke({
    "genre": genre
})

response = llm.invoke(final_prompt)

print("Bot:", response.content)