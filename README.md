# FastAPI Book Management API

A **FastAPI-based REST API** for managing books, built using:

- **FastAPI** for API development
- **PostgreSQL** as the database
- **Docker** for containerization
- **SQLAlchemy ORM** for database operations
- **Pydantic** for data validation

---

## 🚀 Features

- Create and fetch books with ease
- PostgreSQL database with Docker
- Clear separation of layers (Clean Architecture style)
- Auto-generated Swagger documentation (`/docs`)
- API response models with validation
- Dockerized database and UI for PostgreSQL

---

## 🗂️ Project Structure

```
Python-learn/
│
├── app/
│   ├── __init__.py
│   │
│   ├── main.py                 # FastAPI entry point
│   │
│   ├── core/                   # Core configuration
│   │   ├── __init__.py
│   │   └── config.py           # Future configs (DB URL, settings, etc.)
│   │
│   ├── api/                    # API layer (routes, request/response models)
│   │   ├── __init__.py
│   │   └── v1/
│   │       ├── __init__.py
│   │       └── book_routes.py  # CRUD endpoints for books
│   │
│   ├── domain/                 # Entities and core business rules
│   │   ├── __init__.py
│   │   └── book_entity.py      # Book entity
│   │
│   ├── application/            # Use cases / service layer
│   │   ├── __init__.py
│   │   └── book_service.py     # Business logic for CRUD operations
│   │
│   └── infrastructure/         # Persistence and external services
│       ├── __init__.py
│       └── book_repository.py  # In-memory repository (later DB)
│
├── requirements.txt            # Python dependencies
└── README.md
```

### API Layer (book_routes.py)

Receives HTTP requests
Validates data using Pydantic models
Calls book_service.py methods

### Service Layer (book_service.py)

Contains business logic (e.g., validation, rules)
Talks to book_repository.py to fetch or update data

### Repository Layer (book_repository.py)

Manages data storage (initially an in-memory list)
Can later be replaced with DB access

### Domain Layer (book_entity.py)

Defines the core entity (Book) and its attributes.

## 🐳 Docker Setup (PostgreSQL + pgAdmin)

This project comes with a **Docker Compose file** to spin up:

- PostgreSQL database
- pgAdmin (web UI for managing PostgreSQL)

### **docker-compose.yml**

```yaml
version: "3.9"

services:
  db:
    image: postgres:15
    container_name: fastapi_postgres
    environment:
      POSTGRES_USER: admin
      POSTGRES_PASSWORD: admin
      POSTGRES_DB: bookdb
    ports:
      - "5432:5432"
    volumes:
      - postgres_data:/var/lib/postgresql/data

  pgadmin:
    image: dpage/pgadmin4
    container_name: fastapi_pgadmin
    environment:
      PGADMIN_DEFAULT_EMAIL: admin@admin.com
      PGADMIN_DEFAULT_PASSWORD: admin
    ports:
      - "5050:80"
    depends_on:
      - db

volumes:
  postgres_data:
```

### Run the containers

```
docker-compose up -d
```

1. pgAdmin UI URL: http://localhost:5050
1. Login with:
    1. Email: <admin@admin.com>
    1. Password: admin

## Local Development Setup

Clone the repository

```bash
git clone https://github.com/your-username/python-learn.git
cd python-learn
```

Create a virtual environment

```bash
python -m venv venv
```

Activate the environment: Windows (Git Bash)

```bash
source venv/Scripts/activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

## Requirements

Example [requirements.txt](./requirements.txt) file:

```py
fastapi
uvicorn
sqlalchemy
psycopg2-binary
pydantic
python-dotenv
```

### Install them manually:

```sh
pip install fastapi uvicorn sqlalchemy psycopg2-binary pydantic python-dotenv
```

## Database Configuration

`database.py`

```py
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

DATABASE_URL = "postgresql://admin:admin@localhost:5432/bookdb"

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()

# Dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
```

## Run the Application

Start FastAPI server:

```
uvicorn main:app --reload
```

## API Endpoints

Swagger UI:

URL: [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)

### Create a Book

`POST /api/v1/books/`

Request Body

```json
{
  "title": "Clean Code",
  "author": "Robert C. Martin",
  "description": "A handbook of agile software craftsmanship",
  "rating": 5,
  "stocked": true
}
```

#### Response (201 Created)

```json
{
  "id": 1,
  "title": "Clean Code",
  "author": "Robert C. Martin",
  "description": "A handbook of agile software craftsmanship",
  "rating": 5,
  "stocked": true
}
```

### Get All Books

`GET /api/v1/books/`

Response

```json
[
  {
    "id": 1,
    "title": "Clean Code",
    "author": "Robert C. Martin",
    "description": "A handbook of agile software craftsmanship",
    "rating": 5,
    "stocked": true
  }
]
```

🧪 Testing

Run tests using pytest:

pytest

💡 Tips

If database changes, run:

```bash
docker-compose down -v
docker-compose up -d
```

This clears old database volumes and starts fresh.

To apply schema changes automatically:

```py
from app.infrastructure.database import Base, engine
from app.domain.book_entity import Book

Base.metadata.create_all(bind=engine)
```

## License

This project is licensed under the MIT License - see the LICENSE
 file for details.

## Author

Paramasivam Gnanasekaran
A passionate developer exploring Python, FastAPI, and clean architecture for scalable backend development.

---

## **How to Use**

1. Copy this content into a file named `README.md` at the root of your project.
2. It covers:
   - Docker setup  
   - Local setup  
   - Project structure  
   - Example API requests/responses  
   - Database configuration.  
3. Provides clear instructions for anyone starting fresh with your project.
