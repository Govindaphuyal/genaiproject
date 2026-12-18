from langchain_community.document_loaders import TextLoader 
from langchain_text_splitters import CharacterTextSplitter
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
loader=TextLoader("rag/notes.txt")
doc=loader.load()
# print(doc[0].page_content)
text_splitter = CharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=10,
    separator="\n"
)
text=text_splitter.split_text(doc[0].page_content)[0]
# text=text_splitter.create_documents([doc[0].page_content])
final_prompt=prompt.invoke(
    {"genre":text}
    )
result=llm.invoke(final_prompt) 
print(result)