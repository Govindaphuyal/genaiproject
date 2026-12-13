from dotenv import load_dotenv
from langchain_mistralai import ChatMistralAI
from langchain_core.messages import AIMessage, HumanMessage, SystemMessage

load_dotenv()

llm = ChatMistralAI(
    model="mistral-large-latest",
    temperature=0
)

print("Choose your AI personality")
print("1. Funny AI")
print("2. Sad AI")
print("3. Happy AI")

choice = int(input("Tell me your choice: "))

if choice == 1:
    mode = "You are a funny AI agent"
elif choice == 2:
    mode = "You are a sad AI agent"
elif choice == 3:
    mode = "You are a happy AI agent"
else:
    mode = "You are a helpful AI agent"

messages = [
    SystemMessage(content=mode)
]

while True:
    print("__________ AI Chat (Enter 0 to exit) __________")

    prompt = input("You:")

    if prompt == "0":
        break

    messages.append(HumanMessage(content=prompt))

    response = llm.invoke(messages)

    messages.append(AIMessage(content=response.content))

    print("Bot:", response.content)

print(messages)