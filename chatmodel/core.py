
from dotenv import load_dotenv
from langchain_mistralai import ChatMistralAI
from langchain_core.prompts import ChatPromptTemplate

load_dotenv()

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

genre = input("Tell me your preferred movie genre: ")

final_prompt = prompt.invoke({
    "genre": genre
})

response = llm.invoke(final_prompt)

print("Bot:", response.content)
