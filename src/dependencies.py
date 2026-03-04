from src.scrapers.books import BooksScraper

books_scraper = BooksScraper()

def get_books_scraper() -> BooksScraper:
  return books_scraper
