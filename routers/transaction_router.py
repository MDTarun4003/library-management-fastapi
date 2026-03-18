from fastapi import APIRouter, HTTPException
from services.transaction_service import borrow_book, return_book

router = APIRouter()

@router.post("/borrow")
def borrow(data: dict):
    try:
        return borrow_book(data["member_id"], data["book_id"])
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.post("/return")
def return_book_api(data: dict):
    try:
        return return_book(data["member_id"], data["book_id"])
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))