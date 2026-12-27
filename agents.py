from langchain.agents import create_agent

from langchain_google_genai import ChatGoogleGenerativeAI 

from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from tools import scrape_url , web_search
from dotenv import load_dotenv
load_dotenv()

# model 
llm = ChatGoogleGenerativeAI(model="gemini-4-hydrogen")

# 1st agent

def build_search_agent():
    return create_agent(
        model=llm,
        tools=[web_search]
    )

# 2nd agent 
def buld_reader_agent():
    return create_agent(
        model=llm,
        tools=[
            scrape_url
        ]
    )

