from langchain_openai import OpenAIEmbeddings
from dotenv import load_dotenv
load_dotenv()
embeddings = OpenAIEmbeddings(
    model="text-embedding-3-large",
    dimensions=34
)
texts=[
    "hello",
    "thak"
]
# vector=embeddings.embed_query("you are learning genai")
vector=embeddings.embed_documents(texts)

print(vector)