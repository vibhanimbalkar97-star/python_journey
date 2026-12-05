# import libraries
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.tools import tool
from tavily import TavilyClient
from langchain_core.messages import HumanMessage, ToolMessage
import os
import requests

load_dotenv()

# create tools

# weather tool
@tool
def get_weather(city:str) -> str:
    """Get current weather information for a given city."""

    url = "https://api.openweathermap.org/data/2.5/weather"

    params = {
        "q"    :city,
        "appid": os.getenv("OPENWEATHER_API_KEY"),
        "units": "metric"
    }

    try: 
        response=requests.get(url, params=params)
        response.raise_for_status()

        data = response.json()
        print(data)

        temp        = data["main"]["temp"]
        feels_like  = data["main"]["feels_like"]
        humidity    = data["main"]["humidity"]
        description = data["weather"][0]["description"]

        return (
            f"Weather in {city}: {description}, "
            f"Temperature: {temp}°C, "
            f"Feels like: {feels_like}°C, "
            f"Humidity: {humidity}%"
        )

    except requests.RequestException as e:
        return f"Weather API error: {str(e)}"

# print(get_weather.invoke("Pune"))

# news tool
tavily_client = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))

@tool
def get_news(city: str) -> str:
    """Get latest news about a city"""
    
    response = tavily_client.search(
        query=f"latest news in {city}",
        search_depth="basic",
        max_results=3
    )
    
    results = response.get("results", [])
    
    if not results:
        return f"No news found for {city}"
    
    news_list = []
    
    for r in results:
        title = r.get("title", "No title")
        url = r.get("url", "")
        snippet = r.get("content", "")
        
        news_list.append(
            f"- {title}\n  🔗 {url}\n  📝 {snippet[:100]}..."
        )
    
    return f"Latest news in {city}:\n\n" + "\n\n".join(news_list)

# print(get_news.invoke("pune"))

# 🧠 LLM Setup
 
llm = ChatGroq(model='openai/gpt-oss-20b')

tools = {
    "get_weather": get_weather,
    "get_news"   : get_news
}

# bind
llm_with_tool = llm.bind_tools([get_weather, get_news])

# Agent loop = very important
messages = []

print("City Intelligence system")
print("Type Exit to quit")

while True:
    user_input = input("You: ")
    if user_input.lower() == "Exit":
        break

    messages.append(HumanMessage(user_input))

    # get the result of tools
   
