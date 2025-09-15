# Future configs (DB URL, settings, etc.)
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    PROJECT_NAME: str = "Bookstore API"
    # DATABASE_URL: str = "postgresql://bookstore_user:bookstore_pass@db:5432/bookstore_db"
    DATABASE_URL: str = "postgresql://bookstore_user:bookstore_pass@localhost:5432/bookstore_db"

    class Config:
        env_file = ".env"

settings = Settings()
