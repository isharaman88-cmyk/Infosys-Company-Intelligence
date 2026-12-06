
import sqlite3
import pandas as pd
import os

os.makedirs("data", exist_ok=True)

conn = sqlite3.connect("data/infosys.db")

website = pd.read_csv("data/infosys_website_data.csv")
website.to_sql("company_info", conn, if_exists="replace", index=False)

leaders = pd.read_csv("data/infosys_leadership.csv")
leaders.to_sql("leadership", conn, if_exists="replace", index=False)

print("Database created successfully!")
print("Company records:", len(website))
print("Leadership records:", len(leaders))

conn.close()
