from fastapi.testclient import TestClient
from main import app
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(__file__)))

client = TestClient(app)

def test_add_book():
    response = client.post("/books/", json={
        "id": 101,
        "title": "Test Book",
        "author": "Author",
        "isbn": "1234567890123",
        "copies": 3
    })
    assert response.status_code == 200

def test_get_books():
    response = client.get("/books/")
    assert response.status_code == 200
    assert isinstance(response.json(), list)

def test_add_member():
    response = client.post("/members/", json={
        "id": 201,
        "name": "Tarun"
    })
    assert response.status_code == 200


def test_get_member():
    response = client.get("/members/201")
    assert response.status_code == 200


def test_borrow_book():
    # First create book
    client.post("/books/", json={
        "id": 301,
        "title": "Borrow Book",
        "author": "ABC",
        "isbn": "1234567890123",
        "copies": 2
    })

    # Create member
    client.post("/members/", json={
        "id": 401,
        "name": "User"
    })

    # Borrow
    response = client.post("/borrow", json={
        "member_id": 401,
        "book_id": 301
    })

    assert response.status_code == 200

def test_borrow_limit():
    # create book
    client.post("/books/", json={
        "id": 500,
        "title": "Limit Book",
        "author": "ABC",
        "isbn": "1234567890123",
        "copies": 5
    })

    # create member
    client.post("/members/", json={
        "id": 600,
        "name": "Limit User"
    })

    # borrow 3 times
    for _ in range(3):
        client.post("/borrow", json={
            "member_id": 600,
            "book_id": 500
        })

    # 4th should fail
    response = client.post("/borrow", json={
        "member_id": 600,
        "book_id": 500
    })

    assert response.status_code == 400