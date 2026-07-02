# F1 2026 Scraper

A Python web scraper that pulls live 2026 Formula One season data from Wikipedia and saves it to CSV files.

## What it scrapes
- **Race Calendar** — all 22 races with circuit name and date
- **Driver Standings** — all 22 drivers with current championship points

## Libraries used
- `requests` — fetches the Wikipedia page
- `beautifulsoup4` — parses the HTML and extracts table data
- `csv` — saves the extracted data to CSV files

## How to run
1. Install dependencies:
pip install requests beautifulsoup4
2. Run the scraper:
python scraper.py

## Output
Two CSV files will be created in the same folder:
- `race_calendar.csv` — Round, Grand Prix, Date
- `driver_standings.csv` — Position, Driver, Points

## Notes
- Data is fetched live from Wikipedia every time the script runs
- CSV files are overwritten with fresh data on each run