from langchain_community.document_loaders import PyPDFLoader 
loader=PyPDFLoader("rag/RNN.pdf")
pdf=loader.load()
print(pdf[12].page_content)
