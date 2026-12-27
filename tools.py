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
    results = tavily.search(query=query,max_results=5)

    out=[]
    for r in results['results']:
        out.append(
            f"Title:{r['title']}\nURL:{r['url']}\nSnippet:{r['content'][:300]}\n"
        )

    return "\n----\n".join(out)


# print(web_search.invoke('give me news about bangladesh now'))

@tool
def scrape_url(url:str)->str:
    """scrape and return clean text content from provided url for deeper reading"""

    try:
        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/131.0.0.0 Safari/537.36"
        }

        response = requests.get(
            url,
            headers=headers,
            timeout=15
        )

        response.raise_for_status()

        soup = BeautifulSoup(response.text, "lxml")

        # Remove unnecessary HTML elements
        for element in soup([
            "script",
            "style",
            "nav",
            "footer",
            "header",
            "aside",
            "noscript"
        ]):
            element.decompose()

        # Extract page title
        title = soup.title.get_text(strip=True) if soup.title else "No Title"

        # Extract clean text
        text = soup.get_text(separator=" ", strip=True)

        # Normalize whitespace
        text = " ".join(text.split())

        # Limit extracted content
        text = text[:15000]

        return f"""
        Extracted Content:
        {text}
        """

    except requests.exceptions.Timeout:
        return "Error: Website request timed out."

    except requests.exceptions.HTTPError as e:
        return f"HTTP Error: {str(e)}"

    except requests.exceptions.RequestException as e:
        return f"Request Error: {str(e)}"

    except Exception as e:
        return f"Scraping Error: {str(e)}"



print(scrape_url.invoke("https://www.thedailystar.net/news/bangladesh/news/extradition-or-no-entry-hasina-4370556"))