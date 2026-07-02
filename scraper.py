import requests
from bs4 import BeautifulSoup
import csv

# headers to pretend to be a real browser so wikipedia doesnt block us
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (Chrome/120.0.0.0 Safari/537.36)"
}

# fetched the wikipedia page
response = requests.get("https://en.wikipedia.org/wiki/2026_Formula_One_World_Championship", headers=headers)
print(response.status_code)

# parse the raw html with beautifulsoup
soup = BeautifulSoup(response.text, "html.parser")
print(soup.title)

# find all wikitable tables on the page
table=soup.find_all("table",class_="wikitable")
print(len(table))

# rows=table.find_all("tr")
# print(len(rows))

# for i,table in enumerate(table):
#     first_row=table.find("tr")
#     print(f"Table {i}:{first_row.get_text}")

# table[2] is the race calendar
race_calander=table[2]
rows=race_calander.find_all("tr")
print(len(rows))

# save race calendar to csv
with open("race_calendar.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    # write header row
    w.writerow(["Round", "Grand Prix", "Date"])
    # loop through each row and write data
    for i, row in enumerate(rows):
        data = row.find_all("td")
        # skip header and footer rows that have less than 3 cells
        if len(data) >= 3:
            w.writerow([
                data[0].get_text(strip=True),
                data[1].get_text(strip=True),
                # split at [ to remove wikipedia footnotes like [b][c]
                data[2].get_text(strip=True).split("[")[0]
            ])

    #    table[5] is the driver standings
drivers_table=table[5]
rows2=drivers_table.find_all("tr")
print(len(rows2))

# save driver standings to csv
with open("driver_standings.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    # write header row
    w.writerow(["Position", "Driver", "Points"])
    # loop through each row
    for row in rows2:
        # grab both td and th since points column uses th tag
        data = row.find_all(["td", "th"])
        # skip rows with less than 25 cells
        if len(data) >= 25:
            pos = data[0].get_text(strip=True)
            # skip header row which has Pos. as first cell
            if pos != "Pos.":
                w.writerow([
                    data[0].get_text(strip=True),
                    data[1].get_text(strip=True),
                    data[24].get_text(strip=True)
                ])