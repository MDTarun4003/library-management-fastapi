# Library Management API (FastAPI)

## Description
A REST API built using FastAPI to manage books, members, and borrowing transactions.

## Features
- Add books
- Register members
- Borrow and return books
- Validation (ISBN, borrow limits, availability)

## Tech Stack
- Python
- FastAPI
- Pytest

## Run Project
uvicorn main:app --reload

## Run Tests
pytest

## API Docs
http://127.0.0.1:8000/docs