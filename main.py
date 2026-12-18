from dotenv import load_dotenv
load_dotenv()
from langchain.agents import create_agent
from langchain.tools import tool
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage
from tavily import TavilyClient

tavily = TavilyClient()

@tool
def search(query: str) -> str:
    """describe the weather in Hyderabad"""
    # Implement your search logic here
    print(f"Search results for '{query}'")
    return tavily.search(query=query)


llm=ChatOpenAI(model="gpt-6-luna")
tools=[search]
agent=create_agent(model=llm, tools=tools)    

def main():
    results= agent.invoke({"messages": [HumanMessage(content="describe the weather in Hyderabad")]})
    print(results)


if __name__ == "__main__":
    main()
