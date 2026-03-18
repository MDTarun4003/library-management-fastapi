from storage.db import books
from models.book import Book

def create_book(data):
    if len(data["isbn"]) != 13:
        raise ValueError("ISBN must be 13 characters")

    book = Book(**data)
    books.append(book)
    return book


def get_books():
    return books