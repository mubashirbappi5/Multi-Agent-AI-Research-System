from langchain.tools import tool
import requests
from dotenv import load_dotenv
from bs4 import BeautifulSoup
from tavily import TavilyClient
import os
load_dotenv()


# tavily tool 


tavily = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))

@tool
def web_search(query:str)->str:
    """Search the web for recent and reliable informatin on a topic.Return a title ,url and snippets"""
    result = tavily.search(query=query,max_results=5)

    return result


test =web_search.invoke("what is the recent news about bangladesh")

print(test)