from fastapi import FastAPI
from routers.book_router import router as book_router
from routers.member_router import router as member_router
from routers.transaction_router import router as transaction_router

app = FastAPI()

app.include_router(book_router)
app.include_router(member_router)
app.include_router(transaction_router)