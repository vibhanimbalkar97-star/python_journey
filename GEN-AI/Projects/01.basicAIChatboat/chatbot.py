from langchain_mistralai import ChatMistralAI
from dotenv import load_dotenv
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage

load_dotenv()

model = ChatMistralAI(model='deepseek-v4-1-flash-1017')

# by using list
messages = [
    SystemMessage(content="You are a funny AI agent")
]

print("---------- Welcome, write 0 to exit--------")

while True:
    prompt = input("You: ")
    messages.append(HumanMessage(content=prompt))
    if prompt == "0":
        break

    response = model.invoke(messages)
    messages.append(AIMessage(content=response.content))
    print("Bot: ", response.content)

print(messages)
