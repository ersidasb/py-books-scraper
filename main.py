import uvicorn
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from src.routers import (
    scrape_route
)
from src.scrapers.books import BooksScraper

app = FastAPI()

origins = [
    "*",  # only for dev
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["Authorization"],
)

app.include_router(scrape_route)

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000)
