from fastapi import FastAPI
from app.api.v1.book_routes import router as book_router

app = FastAPI(title="Bookstore API", version="1.0.0")

app.include_router(book_router, prefix="/api/v1/books", tags=["Books"])

@app.get("/")
def health_check():
    return {"message": "Welcome to the Bookstore API"}
