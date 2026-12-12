from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
llm=HuggingFaceEndpoint(
repo_id="deepseek-ai/DeepSeek-R1-0528")
model=ChatHuggingFace(llm=llm)
response=model.invoke("Explain artificial intelligence in simple words.")
print(response.content)