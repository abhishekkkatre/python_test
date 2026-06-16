import requests
from bs4 import BeautifulSoup
import json

url = "http://quotes.toscrape.com"

response = requests.get(url)

soup = BeautifulSoup(response.text, "html.parser")

quotes_data = []

quotes = soup.find_all("div", class_="quote")

for q in quotes:
    quote = q.find("span", class_="text").text
    author = q.find("small", class_="author").text

    quotes_data.append({
        "quote": quote,
        "author": author
    })

    if author == "albert einstein":
        print("albert einstein:")
        print(quote)
        print()

with open("quotes.json", "w") as file:
    json.dump(quotes_data, file, indent=4)

print("total quotes scraped:", len(quotes_data))