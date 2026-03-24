import requests
from bs4 import BeautifulSoup

def run_search(query):
    url = "https://duckduckgo.com/html/"
    params = {"q": query}

    headers = {"User-Agent": "Mozilla/5.0"}

    res = requests.post(url, data=params, headers=headers)
    soup = BeautifulSoup(res.text, "html.parser")

    results = []

    for a in soup.select("a.result__a"):
        results.append(a.get_text())

    return results
