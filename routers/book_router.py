from fastapi import APIRouter, HTTPException
from services.book_service import create_book, get_books

router = APIRouter()

@router.post("/books/")
def add_book(book: dict):
    try:
        return create_book(book)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.get("/books/")
def list_books():
    return get_books()