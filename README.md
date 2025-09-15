# python-learn

Learning a python app.

## Clean Architecture

Folder structure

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

## High-Level Flow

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