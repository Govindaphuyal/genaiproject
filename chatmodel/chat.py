from dotenv import load_dotenv
load_dotenv()
import os
from langchain.chat_models import init_chat_model
model = init_chat_model(
    "mistral-small-latest",
    model_provider="mistralai",
     api_key=os.getenv("MISTRAL_API_KEY"),
    temperature=0.7
)
response=model.invoke("what is cricket?")
print(response.content)
