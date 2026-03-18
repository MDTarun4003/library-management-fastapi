from storage.db import books, members

MAX_BORROW = 3


def borrow_book(member_id, book_id):
    member = next((m for m in members if m.id == member_id), None)
    book = next((b for b in books if b.id == book_id), None)

    if not member:
        raise ValueError("Member not found")

    if not book:
        raise ValueError("Book not found")

    if book.copies <= 0:
        raise ValueError("No copies available")

    if len(member.borrowed_books) >= MAX_BORROW:
        raise ValueError("Borrow limit reached")

    book.copies -= 1
    member.borrowed_books.append(book_id)

    return {"message": "Book borrowed successfully"}


def return_book(member_id, book_id):
    member = next((m for m in members if m.id == member_id), None)
    book = next((b for b in books if b.id == book_id), None)

    if not member or not book:
        raise ValueError("Invalid member or book")

    if book_id not in member.borrowed_books:
        raise ValueError("This book was not borrowed by member")

    book.copies += 1
    member.borrowed_books.remove(book_id)

    return {"message": "Book returned successfully"}