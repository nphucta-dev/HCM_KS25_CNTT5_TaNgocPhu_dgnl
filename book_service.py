
from fastapi import HTTPException,status
from models import Categories,Books
from database import Base, engine
from sqlalchemy.orm import Session

Base.metadata.create_all(bind=engine)

def get_books_service(db: Session):
    books = db.query(Books).all()

    return books

def create_book_service(db: Session, data: dict):
    try:
        new_book =  Books(**data)

        db.add(new_book)
        db.flush()
        db.refresh(new_book)
        return new_book
    except Exception:
        db.rollback()