from pydantic import Field
from typing import Union

from src.schemas.base import SchemaBase
from src.schemas.books import BooksResponseWrapper

class ScrapeRequest(SchemaBase):
  url: str = Field(..., description="URL of the site to scrape")

ScrapeResponse = Union[BooksResponseWrapper]
