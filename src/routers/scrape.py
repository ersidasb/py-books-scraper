import asyncio
from fastapi import APIRouter, Depends, HTTPException, status

from src.schemas.scrape import ScrapeRequest, ScrapeResponse
from src.schemas.books import BooksResponseWrapper

from src.dependencies import get_books_scraper, BooksScraper

scrape_route = APIRouter(prefix="/scrape", tags=["Scrape"])

@scrape_route.post("/", response_model=ScrapeResponse)
async def scrape_url(
    payload: ScrapeRequest,
    scraper: BooksScraper = Depends(get_books_scraper),
):
    #add scraper selection by url (from payload)
    data = await scraper.scrape_all_books()
    return BooksResponseWrapper(source="books", total=len(data), books=data)
