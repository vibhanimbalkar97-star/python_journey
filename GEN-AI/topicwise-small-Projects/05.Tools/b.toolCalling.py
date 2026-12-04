from dotenv import load_dotenv
from langchain_groq import ChatGroq
from rich import print
from langchain.tools import tool
from langchain_core.messages import HumanMessage


load_dotenv()

#1 creating a tool 
@tool
def get_text_length(text:str)->int:
    """Return the number of characters from given text"""
    return len(text)

tools = {
    'get_text_length':get_text_length
}

llm = ChatGroq(model='openai/gpt-oss-20b')

#tool binding 
llm_with_tool = llm.bind_tools([get_text_length])

# maintain history
messages = []
prompt = input("You: ")
query  = HumanMessage(prompt)
messages.append(query) 

result = llm_with_tool.invoke(messages)
messages.append(result)

if result.tool_calls:
    tool_name = result.tool_calls[0]["name"]
    tool_message=tools[tool_name].invoke(result.tool_calls[0])
    messages.append(tool_message)

result = llm_with_tool.invoke(messages)
print(result.content)
