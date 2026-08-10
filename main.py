from fastapi import FastAPI, status, HTTPException,Depends
from pydantic import BaseModel
from sqlalchemy import text
from sqlalchemy.orm import Session
from database import get_db
from models import Categories, Books
from book_service import get_books_service,create_book_service

app = FastAPI()

class CreateBook(BaseModel):
    book_code: str
    price: float
    category_id: int



@app.get("/health", tags= ["HEALTH"], status_code=status.HTTP_200_OK)
def check_health():
    return {
        "statusCode": 200,
        "error": "null",
        "message": "API đang chạy",
        "data": "null"
    }

@app.get("/database", tags= ["DATABASE"], status_code=status.HTTP_200_OK)
def check_conect_db(db: Session = Depends(get_db)):
    try:
        db.execute(text("SELECT 1"))
    except Exception:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR)
    else:
        return {
            "statusCode": 200,
            "error": "null",
            "message": "API đang chạy",
            "data": "null"
        }

@app.get("/books", tags= ['BOOKS'], status_code=status.HTTP_200_OK)
def get_books(db:  Session = Depends(get_db)):
    books = get_books_service(db)

    return {
            "statusCode": 200,
            "error": "null",
            "message": "Lấy danh sách thành công thành công",
            "data": books
        }


@app.post("/books", tags=["BOOKS"])
def create_book(body_request: CreateBook, db: Session = Depends(get_db)):
    try:
        new_book = create_book_service(db, body_request.model_dump())

        return {
            "statusCode": 201,
            "error": "null",
            "message": "Tạo thành công sách mới",
            "data": new_book
        }
    except Exception as e:
        raise  HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Dữ liệu không hợp lệ")