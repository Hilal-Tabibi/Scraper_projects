# Scrapers_project# Books Scraper

A Python script that collects the title and price of every book
from books.toscrape.com (a practice site made for learning scraping)
and saves them to a CSV file.

## What it does
- Visits all 50 pages of the catalogue
- Extracts the title and price of each book (1,000 books)
- Saves the results to books.csv, which opens in Excel or LibreOffice

## How to run
1. Install the libraries: pip install -r requirements.txt
2. Run: python3 scraper.py

## Tools used
Python, requests, BeautifulSoup

## Sample output
See books.csv

## Notes
Waits one second between pages to avoid overloading the site.
I can adapt this to collect other public data into CSV or Excel.
