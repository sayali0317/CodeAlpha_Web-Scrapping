import requests
from bs4 import BeautifulSoup
import pandas as pd

base_url = "https://books.toscrape.com/catalogue/page-{}.html"

data = []

for page in range(1, 4):  # pages 1 to 3
    if page == 1:
        url = "https://books.toscrape.com/"
    else:
        url = base_url.format(page)

    response = requests.get(url)
    soup = BeautifulSoup(response.text, "html.parser")

    books = soup.find_all("article", class_="product_pod")

    for book in books:
        title = book.h3.a["title"]
        price = book.find("p", class_="price_color").text
        availability = book.find("p", class_="instock availability").text.strip()
        rating = book.p["class"][1]

        data.append({
            "Title": title,
            "Price": price,
            "Availability": availability,
            "Rating": rating
        })

    # Stop once we have 50+ records
    if len(data) >= 50:
        break

# Create DataFrame
df = pd.DataFrame(data)

# Save dataset
df.to_csv("book_products_50plus.csv", index=False)

print(f"Scraping completed. Total records scraped: {len(df)}")
