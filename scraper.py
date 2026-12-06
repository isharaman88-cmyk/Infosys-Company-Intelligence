
import requests
from bs4 import BeautifulSoup
import pandas as pd
import os
from datetime import datetime

url = "https://www.infosys.com/"

headers = {
    "User-Agent": "Mozilla/5.0"
}

response = requests.get(url, headers=headers, timeout=20)

print("HTTP Status:", response.status_code)

if response.status_code == 403:
    print("Website blocked automated access.")
    print("Using previously collected website data.")

    if os.path.exists("data/infosys_website_data.csv"):
        print("Existing website dataset is available.")
        exit()
    else:
        print("No existing dataset found.")
        exit()

response.raise_for_status()

soup = BeautifulSoup(response.text, "html.parser")

title = soup.title.get_text(strip=True) if soup.title else ""

description_tag = soup.find(
    "meta", attrs={"name": "description"}
)

description = (
    description_tag.get("content", "")
    if description_tag else ""
)

headings = [
    h.get_text(" ", strip=True)
    for h in soup.find_all(["h1", "h2", "h3"])
]

links = [
    {
        "Link_Text": a.get_text(" ", strip=True),
        "URL": a.get("href")
    }
    for a in soup.find_all("a", href=True)
    if a.get_text(" ", strip=True)
]

os.makedirs("data", exist_ok=True)

company_data = pd.DataFrame([{
    "Company": "Infosys",
    "Website": url,
    "Page_Title": title,
    "Description": description,
    "Headings": " | ".join(headings),
    "Scraped_Date": datetime.now().strftime("%Y-%m-%d")
}])

company_data.to_csv(
    "data/infosys_website_data.csv", index=False
)

pd.DataFrame(links).to_csv(
    "data/infosys_website_links.csv", index=False
)

print("Website data saved!")
print("Headings collected:", len(headings))
print("Links collected:", len(links))
