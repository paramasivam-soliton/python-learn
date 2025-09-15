from fastapi import FastAPI
from app.api.v1.book_routes import router as book_router
from app.infrastructure.database import Base, engine

# Create tables on startup
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Bookstore API",
    version="1.0.0",
    description="A simple API to manage books with PostgreSQL."
)

app.include_router(book_router, prefix="/api/v1/books", tags=["Books"])

@app.get("/")
def health_check():
    return {"message": "Welcome to the Bookstore API"}
