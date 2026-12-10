
import streamlit as st
import pandas as pd
import plotly.express as px
import os

st.set_page_config(
    page_title="Infosys | Intelligence Dashboard",
    page_icon="📊",
    layout="wide"
)

# THEME
st.markdown("""
<style>
.stApp {background-color:#f5f7fb;}
.block-container {padding-top:1.5rem; padding-bottom:2rem;}
h1,h2,h3 {color:#12345a;}
[data-testid="stMetric"] {
    background:white;
    padding:20px;
    border-radius:12px;
    border:1px solid #e0e7f0;
    box-shadow:0 3px 10px rgba(20,50,90,.05);
}
[data-testid="stMetricLabel"] {color:#64748b;}
[data-testid="stMetricValue"] {color:#12345a;}
.stTabs [data-baseweb="tab-list"] {
    gap:12px;
}
.stTabs [data-baseweb="tab"] {
    background:white;
    border-radius:8px 8px 0 0;
    padding:12px 22px;
}
</style>
""", unsafe_allow_html=True)

# DATA
base = os.path.dirname(os.path.abspath(__file__))
folder = os.path.join(base, "data")

@st.cache_data
def load_file(filename):
    path = os.path.join(folder, filename)
    if os.path.exists(path):
        return pd.read_csv(path)
    return pd.DataFrame()

leaders = load_file("infosys_leadership.csv")
website = load_file("infosys_website_data.csv")

leaders.columns = leaders.columns.str.strip()
website.columns = website.columns.str.strip()

# HEADER
st.markdown("## 📊 INFOSYS")
st.title("Company Intelligence Dashboard")
st.caption("CORPORATE RESEARCH  |  LEADERSHIP ANALYTICS  |  WEBSITE INSIGHTS")

st.divider()

# KPI CARDS
company_count = leaders["Company"].nunique() if "Company" in leaders else 0
designation_count = leaders["Designation"].nunique() if "Designation" in leaders else 0

c1,c2,c3,c4 = st.columns(4)
c1.metric("Leadership Members",len(leaders))
c2.metric("Companies",company_count)
c3.metric("Designations",designation_count)
c4.metric("Website Records",len(website))

st.divider()

# TABS
tab1,tab2,tab3 = st.tabs([
    "📈 Executive Overview",
    "👥 Leadership Analytics",
    "🌐 Website Research"
])

# EXECUTIVE OVERVIEW
with tab1:

    st.subheader("Executive Summary")

    st.write(
        "Explore the available Infosys leadership dataset and corporate website research."
    )

    left,right = st.columns(2)

    with left:
        st.markdown("#### Leadership by Designation")

        if "Designation" in leaders and not leaders.empty:
            chart_data = leaders["Designation"].value_counts().reset_index()
            chart_data.columns = ["Designation","Members"]

            fig = px.bar(
                chart_data,
                x="Designation",
                y="Members",
                color="Members",
                text="Members",
                template="plotly_white"
            )
            fig.update_layout(
                xaxis_tickangle=-35,
                margin=dict(t=25,b=70,l=20,r=20)
            )
            st.plotly_chart(fig,use_container_width=True)

    with right:
        st.markdown("#### Leadership Composition")

        if "Designation" in leaders and not leaders.empty:
            fig = px.pie(
                chart_data,
                names="Designation",
                values="Members",
                hole=0.55,
                template="plotly_white"
            )
            fig.update_layout(margin=dict(t=25,b=20,l=20,r=20))
            st.plotly_chart(fig,use_container_width=True)

    st.markdown("#### Leadership Directory")
    st.dataframe(leaders,use_container_width=True,hide_index=True)

    st.info(
        f"Dataset coverage: {len(leaders)} leadership records "
        f"and {len(website)} website research records."
    )

# LEADERSHIP ANALYTICS
with tab2:

    st.subheader("Leadership Analytics")
    st.caption("Search, filter and explore leadership information.")

    if leaders.empty:
        st.warning("Leadership data is unavailable.")
    else:
        filtered = leaders.copy()

        c1,c2 = st.columns(2)

        with c1:
            search = st.text_input("🔎 Search Leader")

        with c2:
            roles = (
                sorted(leaders["Designation"].dropna().unique())
                if "Designation" in leaders else []
            )
            selected = st.multiselect("Filter Designation",roles)

        if search and "Name" in filtered:
            filtered = filtered[
                filtered["Name"].astype(str).str.contains(
                    search,case=False,na=False
                )
            ]

        if selected and "Designation" in filtered:
            filtered = filtered[
                filtered["Designation"].isin(selected)
            ]

        st.metric("Filtered Members",len(filtered))

        if "Designation" in filtered and not filtered.empty:
            counts = filtered["Designation"].value_counts().reset_index()
            counts.columns = ["Designation","Members"]

            fig = px.bar(
                counts,
                x="Designation",
                y="Members",
                color="Members",
                text="Members",
                template="plotly_white",
                title="Filtered Leadership Distribution"
            )
            fig.update_layout(xaxis_tickangle=-35)
            st.plotly_chart(fig,use_container_width=True)

        st.dataframe(filtered,use_container_width=True,hide_index=True)

        st.download_button(
            "⬇ Download Leadership Report",
            filtered.to_csv(index=False),
            "infosys_leadership_report.csv",
            "text/csv",
            key="leadership_csv"
        )

# WEBSITE RESEARCH
with tab3:

    st.subheader("Website Research & Keyword Insights")
    st.caption("Explore the collected Infosys website content.")

    if website.empty:
        st.warning("Website data is unavailable.")
    else:
        search_text = st.text_input(
            "🔎 Search Website Content",
            key="web_search"
        )

        filtered_web = website.copy()

        if search_text:
            mask = filtered_web.astype(str).apply(
                lambda col: col.str.contains(
                    search_text,case=False,na=False
                )
            ).any(axis=1)
            filtered_web = filtered_web[mask]

        st.metric("Matching Website Records",len(filtered_web))

        st.dataframe(
            filtered_web,
            use_container_width=True,
            hide_index=True
        )

        st.download_button(
            "⬇ Download Website Report",
            filtered_web.to_csv(index=False),
            "infosys_website_report.csv",
            "text/csv",
            key="website_csv"
        )

        text_cols = filtered_web.select_dtypes(include="object")

        if not text_cols.empty:
            all_text = " ".join(
                text_cols.fillna("").astype(str).values.flatten()
            ).lower()

            words = [
                "digital","technology","services","consulting",
                "artificial intelligence","cloud","innovation",
                "business","global","enterprise"
            ]

            keyword_data = pd.DataFrame({
                "Keyword":words,
                "Frequency":[all_text.count(w) for w in words]
            })

            keyword_data = keyword_data[
                keyword_data["Frequency"] > 0
            ]

            st.markdown("#### Website Keyword Frequency")

            if not keyword_data.empty:
                fig = px.bar(
                    keyword_data,
                    x="Keyword",
                    y="Frequency",
                    color="Frequency",
                    text="Frequency",
                    template="plotly_white"
                )
                st.plotly_chart(fig,use_container_width=True)
                st.dataframe(keyword_data,use_container_width=True)
            else:
                st.info("No matching keywords found.")

# FOOTER
st.divider()
st.caption(
    "Infosys Company Intelligence | Developed using Python, Pandas, Plotly & Streamlit"
)
