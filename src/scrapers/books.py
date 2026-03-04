import re
import asyncio
import aiohttp
import requests
from bs4 import BeautifulSoup

class BooksScraper:
  root_url = "http://books.toscrape.com/"


  def __init__(self):
    self.books = []
    self.categories = []

    self.root_response_html = requests.get(self.root_url)
    self.root_soup = BeautifulSoup(self.root_response_html.text, "html.parser")

    self.categories = self.get_categories()


  def get_categories(self):
    categories = []

    category_elements = self.root_soup.select("ul > li > ul > li > a")

    for element in category_elements:
      category_url = self.root_url + element["href"].rsplit("/", 1)[0]
      category_name = element.text.strip().lower()
      category = {
        "name": category_name,
        "url": category_url
      }

      categories.append(category)

    return categories
  

  async def scrape_all_books(self):
    books = []
    book_urls = await self.get_all_book_urls()
    
    async with aiohttp.ClientSession() as session:
      tasks = []
      for url in book_urls:
        tasks.append(self.get_book_data(session, url))
      responses = await asyncio.gather(*tasks)

      for response in responses:
        books.append(response)

    return books


  async def get_all_book_urls(self):
    book_urls = []

    async with aiohttp.ClientSession() as session:
      tasks = []
      for category in self.categories:
        tasks.append(self.get_book_urls_by_category(session, category))
      responses = await asyncio.gather(*tasks)

      for response in responses:
        book_urls += response

    return book_urls
  

  async def get_book_data(self, session: aiohttp.ClientSession, url):
    book = {}

    async with session.get(url) as book_response:
      html = await book_response.text()
      book_soup = BeautifulSoup(html, "html.parser")

      title = book_soup.select_one(".product_main > h1").text
      product_information = book_soup.select("td")
      upc = product_information[0].text
      price_excluding_tax = product_information[2].text
      price_including_tax = product_information[3].text
      tax = product_information[4].text
      #
      quantity_available = int(re.search(r"\d+", product_information[5].text).group())
      number_of_reviews = int(product_information[6].text)
      category_name = book_soup.select(".breadcrumb > li > a")[2].text.strip().lower()
      review_rating = book_soup.select_one(".star-rating")["class"][1]
      description = book_soup.select_one("article > p").text
      image_url = book_soup.select_one("img")["src"]

      book = {
        "book_url": url,
        "title": title,
        "upc": upc,
        "price_excluding_tax": price_excluding_tax,
        "price_including_tax": price_including_tax,
        "tax": tax,
        "quantity_available": quantity_available,
        "number_of_reviews": number_of_reviews,
        "category": category_name,
        "review_rating": review_rating,
        "description": description,
        "image_url": image_url,
      }

    return book
  

  async def get_book_urls_by_category(self, session: aiohttp.ClientSession, category):
    book_urls = []

    async with session.get(category["url"]) as category_response:
      html = await category_response.text()
      category_soup = BeautifulSoup(html, "html.parser")

      books_results = category_soup.select("form > strong")
      single_page = True if len(books_results) == 1 else False

      if single_page:
        book_urls = self.get_book_urls_from_soup(category_soup)

      else: 
        pages_element = category_soup.select_one(".current")
        total_pages = int(pages_element.text.strip().rsplit(" ", 1)[1])

        tasks = []
        for page in range(total_pages):
          tasks.append(self.get_book_urls_of_category_page(session, category["url"], page + 1))
        responses = await asyncio.gather(*tasks)

        for response in responses:
          book_urls += response

    return book_urls
  

  async def get_book_urls_of_category_page(self, session: aiohttp.ClientSession, category_url, page):
    book_urls = []

    page_url = f"{category_url}/page-{page}.html"
    async with session.get(page_url) as page_response:
      html = await page_response.text()
      page_soup = BeautifulSoup(html, "html.parser")
      book_urls = self.get_book_urls_from_soup(page_soup)

    return book_urls


  def get_book_urls_from_soup(self, soup):
    book_urls = []

    book_elements = soup.select("article > div > a")
    for element in book_elements:
      book_url = self.root_url + element["href"].replace("../../..", "catalogue")
      book_urls.append(book_url)

    return book_urls

