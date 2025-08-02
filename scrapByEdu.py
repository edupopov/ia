#############################################################################################
# Script principal de Web Scraping para books.toscrape.com
# Cria a pasta e o arquivo CSV na área de trabalho, e injeta os dados extraídos diretamente no arquivo
# Eduardo Popovici - MBA Machine Learning Engineering FIAP
#############################################################################################

import subprocess
import os
import requests
from bs4 import BeautifulSoup
import csv
import time

# 1. Garante a criação da pasta
subprocess.run(["python", "criar_pasta.py"], check=True)

# 2. Garante a criação do arquivo CSV vazio com cabeçalhos
subprocess.run(["python", "criar_csv_vazio.py"], check=True)

# 3. Define caminho do arquivo CSV
desktop_path = os.path.join(os.path.expanduser("~"), "Desktop")
output_dir = os.path.join(desktop_path, "scrapByEdu")
csv_path = os.path.join(output_dir, "books.csv")

BASE_URL = "https://books.toscrape.com/catalogue/"
books_data = []

def get_soup(url):
    response = requests.get(url)
    response.raise_for_status()
    return BeautifulSoup(response.text, "html.parser")

def scrape_book_details(book_url):
    soup = get_soup(book_url)
    title = soup.find("h1").text.strip()
    price = soup.find("p", class_="price_color").text.strip()
    availability = soup.find("p", class_="instock availability").text.strip()
    category = soup.find("ul", class_="breadcrumb").find_all("li")[2].text.strip()
    image_url = "https://books.toscrape.com/" + soup.find("img")["src"].replace("../", "")
    rating = soup.find("p", class_="star-rating")["class"][1]
    return [title, price, rating, availability, category, image_url]

def scrape_books():
    page_num = 1
    total_livros = 0
    while True:
        url = f"https://books.toscrape.com/catalogue/page-{page_num}.html"
        print(f"🔍 Coletando página {page_num}...")
        soup = get_soup(url)
        books = soup.find_all("h3")
        if not books:
            break
        for book in books:
            link = book.find("a")["href"].replace("../../", "")
            book_url = BASE_URL + link
            details = scrape_book_details(book_url)
            # Injeta os dados no arquivo CSV (append linha a linha)
            with open(csv_path, mode='a', newline='', encoding='utf-8-sig') as f:
                writer = csv.writer(f)
                writer.writerow(details)
            total_livros += 1
            time.sleep(0.5)
        page_num += 1
    print(f"Extração concluída! {total_livros} livros salvos em {csv_path}")

if __name__ == "__main__":
    scrape_books()
