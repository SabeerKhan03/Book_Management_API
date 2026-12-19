
from fastapi import FastAPI, HTTPException, Query

from pydantic import BaseModel

app = FastAPI()

class BookCreate(BaseModel):
    title : str
    category : str


# Book database (temporary Python dictionary)
books = {
    1: {"title": "Python", "category": "Programming"},
    2: {"title": "SQL", "category": "Database"},
    3: {"title": "FastAPI", "category": "Programming"},
    4: {"title": "Java", "category": "Programming"},
    5: {"title": "PostgreSQL", "category": "Database"}
}


# Home endpoint
@app.get("/")
def home():
    return {"message": "Welcome to my Book Management API!"}


# Show all books
@app.get("/all-books")
def show_books():
    return {"books": books}


# About endpoint
@app.get("/about")
def about():
    return {"message": "This is my first backend project"}


# Get a specific book using Path Parameter
@app.get("/books/{book_id}")
def get_book(book_id: int):

    if book_id not in books:
        raise HTTPException(
            status_code=404,
            detail="Book not found"
        )

    return {
        "book_id": book_id,
        "title": books[book_id]["title"],
        "category": books[book_id]["category"]
    }


# Filter books using Query Parameter
@app.get("/books")
def filter_books(category: str | None = None):

    if category is None:
        return books


    result = {}

    for book_id, book in books.items():

        if book["category"] == category:
            result[book_id] = book

    return result


# Pagination
@app.get("/books-page")
def paginate_books(
    page: int = Query(default=1, ge=1),
    limit: int = Query(default=2, ge=2, le=100) 
):

    start = (page-1) * limit
    end = start+limit

    book_list  = list(books.values())

    result = book_list[start:end]

    return {
        "page": page,
        "limit": limit,
        "books": result
        
    }




@app.post('/books')
def create_book(book : BookCreate):  # tells FastAPI to validate the request body using our Pydantic model.

    new_id = max(books.keys(), default=0) + 1

    books[new_id] = book.model_dump()  # converts the validated Pydantic object into a Python dictionary.
#                          book contains the incoming Django data, validated by Pydantic.

    return {
        "book_id": new_id,
        "book": books[new_id]
    }
    

# put
@app.put("/books/{book_id}")
def update_book(book_id: int, updated_book: BookCreate):

    if book_id not in books:
        raise HTTPException(status_code=404, detail="Book not found")

    books[book_id] = updated_book.model_dump()

    return {
        "message": "Book updated successfully",
        "book_id": book_id,
        "book": books[book_id]
    }



@app.delete("/books/{book_id}")
def delete_book(book_id: int):

    if book_id not in books:
        raise HTTPException(
            status_code=404,
            detail="Book not found"
        )

    deleted_book = books.pop(book_id)

    return {
        "message": "Book deleted successfully",
        "book_id": book_id,
        "deleted_book": deleted_book
    }









