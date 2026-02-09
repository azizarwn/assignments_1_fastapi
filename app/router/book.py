import uuid
from pexpect.screen import HT
from sqlmodel import select
from fastapi import APIRouter, Header, Depends, status, HTTPException
from app.schema.book import BookRequest, BooksListResponse, BookResponse
from app.utils.query_params import standard_params
from app.models.engine import get_db
from app.models.database import Book

book_router = APIRouter(tags=["Books"])

@book_router.get(path="/books", response_model=BooksListResponse, status_code=status.HTTP_200_OK)
def get_books(db=Depends(dependency=get_db), params=Depends(dependency=standard_params), authorization: str = Header(default=None)):
    if not authorization:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Missing authorization header")
    
    stmt = select(Book)
    result = db.exec(stmt)
    books = result.all()

    return {"data": books, "limit": params["limit"]}

@book_router.post(path="/books", status_code=status.HTTP_201_CREATED)
def create_book(body: BookRequest, db=Depends(dependency=get_db)):

    new_book = Book(title=body.title, author=body.author, page=body.page, is_bestseller=body.is_bestseller) 
    db.add(new_book)
    db.commit()

    return {
        "message": "Book added successfully"
    }
    