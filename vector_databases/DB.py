from langchain_community.vectorstores import Chroma
from langchain_openai import OpenAIEmbeddings
from langchain_core.documents import Document
from dotenv import load_dotenv
load_dotenv()
embeddings = OpenAIEmbeddings()
docs = [
    Document(page_content="Python is widely used in Artificial Intelligence.", metadata={"source": "AI_book"}),
    Document(page_content="Pandas is used for data analysis in Python.", metadata={"source": "DataScience_book"}),
    Document(page_content="Neural networks are used in deep learning.", metadata={"source": "DL_book"}),
]
vector_store = Chroma.from_documents(
      documents = docs,
    embedding=embeddings,
    persist_directory="chromaDB"
)
results=vector_store.similarity_search("what is data analysis?",k=2)
for r in results:
    print(r)

retriver=vector_store.as_retriever()
docs=retriver.invoke("what is deep learning?")
for d in docs:
  print(d)

