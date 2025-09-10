import requests
from bs4 import BeautifulSoup

#import Search API and Engine ID
Search_API = open("SEARCH_API").read()
Engine_ID = open("SEARCH_ENGINE_ID").read()

#Fetching the results from Custom Engine
def Fetch_Results(Query, site = "site:bbc.com", Max_Results = 5, Text_Limit=1000):
    #The Search Quary
    Search_Quary = Query

    URl = "https://www.googleapis.com/customsearch/v1"
    Sites = site

    #Setting the Parameters for the Search
    params = {
        "q": Search_Quary + Sites,
        "cx": Engine_ID,
        "key": Search_API,
        "num": Max_Results
    }

    #Actually Fetching the results
    response = requests.get(URl, params=params, timeout=10)
    results = response.json()["items"]

    #Sorting the output
    output = []
    for item in results:
        link = item["link"]

        try:
            # Fetch page HTML
            page = requests.get(link, timeout=10)
            soup = BeautifulSoup(page.text, "html.parser")

            # Extract paragraphs
            paragraphs = soup.find_all("p")
            text = " ".join([p.get_text() for p in paragraphs])

            if Text_Limit:
                text = text[:Text_Limit]

            output.append({"url": link, "text": text})

        except Exception as e:
            output.append({"url": link, "text": f"ERROR: {e}"})

    open("SEARCH_RESULTS", "w").write(str(output))
    return output


if __name__ == "__main__":

    print(Fetch_Results("was the moonlanding fake?", Max_Results = 5))

