
import streamlit as st
import pandas as pd
import os

st.set_page_config(
    page_title="Infosys Intelligence",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Infosys Company Intelligence Dashboard")
st.write("Company Research | Leadership | Business Intelligence")

website_path = "data/infosys_website_data.csv"
leadership_path = "data/infosys_leadership.csv"

if os.path.exists(website_path):
    website = pd.read_csv(website_path)
else:
    website = pd.DataFrame()

if os.path.exists(leadership_path):
    leaders = pd.read_csv(leadership_path)
else:
    leaders = pd.DataFrame()

headings_count = 0
if not website.empty and "Headings" in website.columns:
    headings_count = len(str(website.iloc[0]["Headings"]).split("|"))

col1, col2, col3 = st.columns(3)

col1.metric("Website Records", len(website))
col2.metric("Leadership Records", len(leaders))
col3.metric("Website Headings", headings_count)

st.divider()

tab1, tab2, tab3 = st.tabs([
    "Company Overview",
    "Leadership",
    "Website Research"
])

with tab1:
    st.subheader("Infosys Company Overview")
    if not website.empty:
        st.write("Company:", website.iloc[0]["Company"])
        st.write("Website:", website.iloc[0]["Website"])
        st.write("Description:", website.iloc[0]["Description"])
    else:
        st.warning("Website data not found.")

with tab2:
    st.subheader("Leadership Information")
    if not leaders.empty:
        search = st.text_input("Search leadership by name")
        filtered = leaders[
            leaders["Name"].str.contains(search, case=False, na=False)
        ]
        st.dataframe(filtered, use_container_width=True)
    else:
        st.warning("Leadership data not found.")

with tab3:
    st.subheader("Website Research Data")
    if not website.empty:
        st.dataframe(website, use_container_width=True)

st.subheader("AI-Based Company Text Analysis")

import re
from collections import Counter

if not website.empty:
    text = " ".join(
        website["Description"].fillna("").astype(str)
    ) + " " + " ".join(
        website["Headings"].fillna("").astype(str)
    )

    words = re.findall(r"\b[a-zA-Z]{4,}\b", text.lower())

    stop_words = {"infosys", "with", "from", "your", "this", "that"}

    keywords = Counter(
        word for word in words if word not in stop_words
    )

    top_keywords = pd.DataFrame(
        keywords.most_common(10),
        columns=["Keyword", "Frequency"]
    )

    st.bar_chart(top_keywords.set_index("Keyword"))

st.caption("Infosys Company Intelligence Project | 2026")
