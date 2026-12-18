from langchain_community.document_loaders import TextLoader 
loader=TextLoader("rag/notes.txt")
doc=loader.load()
print(doc[0].page_content)