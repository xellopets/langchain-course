from typing import List
from pydantic import BaseModel,Field

from dotenv import load_dotenv
load_dotenv()

from langchain.agents import create_agent
from langchain.tools import tool
from langchain_core.messages import HumanMessage
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_tavily import TavilySearch

class Source(BaseModel):
    """Schema for the source used by the Agent"""

    url: str = Field(description="The URL of the source")

class AgentResponse(BaseModel):
    """Schema for the response from the Agent"""
    answer: str = Field(description="Thr agent's answer to the query")
    sources: List[Source] = Field(description="The sources used by the Agent")
    howToAppy:str=Field(description="The how to apply to the job")
#from tavily import TavilyClient

#tavily=TavilyClient()

#@tool
#def search(query: str) -> str:
 #   """
  #  Search the web for information.
   # Args:
    #    query: The query to search for.
    #Returns:
    #    The search results.
    #"""
    #print(f"Searching for: {query}")
    #return tavily.search(query=query)

llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash")  # or another Gemini model name
tools = [TavilySearch()]
agent = create_agent(model=llm, tools=tools, response_format=AgentResponse)

def main():
    print("Hello from langchain-course!")
    result=agent.invoke({"messages": [HumanMessage(content="search for 3 job postings for an ai engineer using langchain in the bay area on linkedin and list their details")]})
    print(result)


if __name__ == "__main__":
    main()
