import csv
import time
import requests
from bs4 import BeautifulSoup

with open("books.csv", "w", newline="", encoding="utf-8-sig") as file:
    writer = csv.writer(file)
    writer.writerow(["Title", "Price"])

    for page in range(1, 51):
        url = f"https://books.toscrape.com/catalogue/page-{page}.html"
        web = requests.get(url)
        web.encoding = "utf-8"
        soup = BeautifulSoup(web.text, "html.parser")

        books = soup.find_all("article", class_="product_pod")

        for book in books:
            price = book.find("p", class_="price_color").text
            title = book.find("h3").find("a")["title"]
            writer.writerow([title, price])

        print(f"Page {page} done")
        time.sleep(1)