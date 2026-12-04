from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_tavily import TavilySearch
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

search_tool = TavilySearch(max_results=3)

llm = ChatGroq(model='openai/gpt-oss-20b')

prompt = ChatPromptTemplate.from_template(
    """
    You are helpful assistant

    Summarize the following news in bullet points 
    {news}
"""
)

runnable = prompt | llm | StrOutputParser()

news_result = search_tool.run("Latest AI news of 2026")

result = runnable.invoke({"news": news_result})

print(result)