from uuid import UUID
from pydantic import BaseModel

class BookRequest(BaseModel):
    title: str
    author: str
    page: int
    is_bestseller: bool

class BookResponse(BaseModel):
    id: UUID
    title: str
    author: str
    page: int
    is_bestseller: bool

class BooksListResponse(BaseModel):
    data: list[BookResponse]
    limit: int | None = None
