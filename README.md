# Book Management API

A RESTful backend application built using **Python, FastAPI, SQLAlchemy, and PostgreSQL** to manage book records through CRUD operations.

## Project Overview

The Book Management API provides a backend system to create, retrieve, update, and delete book records stored in a PostgreSQL relational database.

The application uses FastAPI for building REST APIs and SQLAlchemy ORM for database interaction.

## Problem Statement

Managing book records manually can become difficult as the number of records increases.

This project provides a centralized API-based solution that allows clients to perform book management operations while maintaining persistent data storage using PostgreSQL.

## Technologies Used

- Python 3.11
- FastAPI
- PostgreSQL
- SQLAlchemy ORM
- Psycopg 3
- Pydantic
- Uvicorn
- Python-dotenv

## Project Architecture

The application follows a layered backend structure:

- **main.py:** Defines API endpoints and handles incoming HTTP requests.
- **database.py:** Handles database connectivity and session management.
- **models.py:** Defines SQLAlchemy database models.
- **schemas.py:** Defines Pydantic schemas for request validation and response serialization.

### Request Workflow

1. Client sends an HTTP request to the FastAPI application.
2. FastAPI routes the request to the appropriate endpoint.
3. Dependency Injection provides a database session through `Depends(get_db)`.
4. SQLAlchemy ORM performs the required database operation.
5. PostgreSQL stores or retrieves the requested records.
6. The API returns the appropriate response to the client.

## Features

- Create new book records.
- Retrieve all available books.
- Retrieve an individual book using its ID.
- Update existing book information.
- Delete book records.
- PostgreSQL database integration.
- Request validation using Pydantic.
- Database session management using SQLAlchemy.
- HTTP 404 error handling for books that do not exist.

## API Endpoints

| HTTP Method | Endpoint | Description |
|---|---|---|
| GET | `/books` | Retrieve all books |
| GET | `/books/{book_id}` | Retrieve a book by ID |
| POST | `/books` | Create a new book |
| PUT | `/books/{book_id}` | Update an existing book |
| DELETE | `/books/{book_id}` | Delete a book |

### Sample Request

**POST /books**

Request body:

```json
{
  "title": "Python Programming",
  "category": "Technology"
}
```

The API creates a new book record and returns the created book with HTTP status code 201.

### Error Handling

When a requested book ID does not exist, the API returns:

```json
{
  "detail": "Book not found"
}
```

With HTTP status code `404 Not Found`.

## Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_REPOSITORY_URL
cd Book_Management_API
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the environment

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure environment variables

Create a `.env` file in the project root:

```env
DB_USER=your_username
DB_PASSWORD=your_password
DB_HOST=localhost
DB_PORT=5432
DB_NAME=book_management
```

Configure PostgreSQL and ensure the required database and tables are available.

### 6. Run the application

```bash
uvicorn main:app --reload
```

The application will be available at:

`http://127.0.0.1:8000`

### 7. Explore API documentation

FastAPI automatically provides interactive API documentation.

- Swagger UI: `http://127.0.0.1:8000/docs`
- ReDoc: `http://127.0.0.1:8000/redoc`

## Key Backend Concepts Implemented

- RESTful API development
- HTTP methods and status codes
- Object Relational Mapping (ORM)
- PostgreSQL database connectivity
- Dependency Injection
- Database sessions
- Pydantic request and response validation
- Database transactions using commit and refresh
- Exception handling

## Challenges and Learning Outcomes

- Transitioned from an in-memory data storage approach to persistent PostgreSQL storage.
- Understood how FastAPI communicates with relational databases.
- Implemented database session management using SQLAlchemy.
- Learned how Dependency Injection simplifies database session handling.
- Implemented CRUD operations using ORM methods.

## Future Enhancements

- User authentication and authorization.
- Search and filtering functionality.
- Pagination for book records.
- Improved automated testing.
- Docker-based deployment.
- Cloud database integration.

---

**Author:** P. Sabeer Khan

**Project:** Book Management API