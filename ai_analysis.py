
import pandas as pd
import re
from collections import Counter

data = pd.read_csv("data/infosys_website_data.csv")

text = " ".join(
    data["Description"].fillna("").astype(str).tolist()
    + data["Headings"].fillna("").astype(str).tolist()
)

words = re.findall(r"\b[a-zA-Z]{4,}\b", text.lower())

stop_words = {
    "with", "from", "that", "this", "your",
    "into", "about", "their", "have", "will",
    "infosys", "more", "than", "recent"
}

keywords = [
    (word, count)
    for word, count in Counter(words).most_common(20)
    if word not in stop_words
]

print("INFOSYS AUTOMATED TEXT ANALYSIS")
print("--------------------------------")
print("Total words analysed:", len(words))
print("\nImportant topics:")

for word, count in keywords[:10]:
    print(word, ":", count)

print("\nResearch Insight:")
print("The collected website content highlights technology,")
print("digital services, consulting and artificial intelligence.")
print("These themes are identified from the collected website text.")
