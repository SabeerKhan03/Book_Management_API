from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import select

from database import get_db
from models import Book
from schemas import BookCreate, BookResponse


app = FastAPI()


# GET all books
@app.get("/books", response_model=list[BookResponse])
def get_books(db: Session = Depends(get_db)):

    books = db.scalars(select(Book)).all()

    return books


# GET a book by ID
@app.get("/books/{book_id}", response_model=BookResponse)
def get_book(book_id: int, db: Session = Depends(get_db)):

    book = db.get(Book, book_id)

    if book is None:
        raise HTTPException(
            status_code=404,
            detail="Book not found"
        )

    return book


# POST - Create a new book
@app.post("/books", response_model=BookResponse, status_code=201)
def create_book(book: BookCreate, db: Session = Depends(get_db)):

    new_book = Book(
        title=book.title,
        category=book.category
    )

    db.add(new_book)

    db.commit()

    db.refresh(new_book)

    return new_book




# PUT - Update an existing book
@app.put("/books/{book_id}", response_model=BookResponse)
def update_book(
    book_id: int,
    updated_book: BookCreate,
    db: Session = Depends(get_db)
):

    book = db.get(Book, book_id)

    if book is None:
        raise HTTPException(
            status_code=404,
            detail="Book not found"
        )

    book.title = updated_book.title
    book.category = updated_book.category

    db.commit()

    db.refresh(book)

    return book


# DELETE - Delete a book
@app.delete("/books/{book_id}")
def delete_book(book_id: int, db: Session = Depends(get_db)):

    book = db.get(Book, book_id)

    if book is None:
        raise HTTPException(
            status_code=404,
            detail="Book not found"
        )

    db.delete(book)

    db.commit()

    return {"message": "Book deleted successfully"}