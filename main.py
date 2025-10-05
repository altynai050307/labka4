from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Optional

app = FastAPI(title="Кітапхана API")


class Book(BaseModel):
    id: int
    title: str
    author: str
    year: int


class BookCreate(BaseModel):
    title: str
    author: str
    year: int



books: List[Book] = [
    Book(id=1, title="Абай жолы", author="М. Әуезов", year=1942),
    Book(id=2, title="1984", author="Джордж Оруэлл", year=1949),
]



@app.get("/books", response_model=List[Book])
def get_books():
    return books


@app.get("/books/{book_id}", response_model=Book)
def get_book(book_id: int):
    for book in books:
        if book.id == book_id:
            return book
    raise HTTPException(status_code=404, detail="Кітап табылмады")


@app.post("/books", response_model=Book)
def create_book(new_book: BookCreate):
    new_id = max([b.id for b in books], default=0) + 1
    book = Book(id=new_id, **new_book.dict())
    books.append(book)
    return book


@app.put("/books/{book_id}", response_model=Book)
def update_book(book_id: int, updated: BookCreate):
    for i, book in enumerate(books):
        if book.id == book_id:
            books[i] = Book(id=book_id, **updated.dict())
            return books[i]
    raise HTTPException(status_code=404, detail="Кітап табылмады")


@app.delete("/books/{book_id}")
def delete_book(book_id: int):
    for i, book in enumerate(books):
        if book.id == book_id:
            books.pop(i)
            return {"message": "Кітап жойылды"}
    raise HTTPException(status_code=404, detail="Кітап табылмады")
