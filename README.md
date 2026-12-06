
# Infosys Company Intelligence Dashboard

## Project Overview
This project collects and analyzes publicly available company information about Infosys.

## Objectives
- Collect company website information.
- Extract leadership information.
- Store data in an SQLite database.
- Perform automated keyword analysis.
- Display insights through an interactive dashboard.

## Technologies Used
- Python
- Pandas
- BeautifulSoup
- Requests
- SQLite
- Streamlit
- Plotly

## Project Structure
- app.py - Interactive dashboard
- scraper.py - Website scraping
- ai_analysis.py - Automated text analysis
- database.py - Database creation
- data/ - CSV datasets and SQLite database
- screenshots/ - Project screenshots
- requirements.txt - Python dependencies

## How to Run

Install dependencies:

    pip install -r requirements.txt

Run the dashboard:

    streamlit run app.py

## Data Sources
Official Infosys website: https://www.infosys.com/

## Note
The project uses previously collected website data when automated website access is blocked.
