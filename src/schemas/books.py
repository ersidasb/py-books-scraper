from pydantic import Field
from typing import Literal

from src.schemas.base import SchemaBase

class Book(SchemaBase):
    book_url: str = Field(..., description="The URL of the book page")
    title: str = Field(..., description="Title of the book")
    upc: str = Field(..., description="Universal product code of the book")
    price_excluding_tax: str = Field(..., description="Price of the book, without tax")
    price_including_tax: str = Field(..., description="Price of the book, including tax")
    tax: str = Field(..., description="Tax")
    quantity_available: int = Field(..., description="How many books are available in stock")
    number_of_reviews: int = Field(..., description="The number of reviews of the book")
    category: str = Field(..., description="The Category of the book")
    review_rating: str = Field(..., description="How many stars the book is rated for")
    description: str = Field(..., description="The description of the book")
    image_url: str = Field(..., description="The URL of the book cover image")

    
class BooksResponse(SchemaBase):
    total: int
    books: list[Book]

class BooksResponseWrapper(BooksResponse):
    source: Literal["books"]
