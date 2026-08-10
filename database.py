from sqlalchemy.orm import sessionmaker, DeclarativeBase
from sqlalchemy_utils import create_database, database_exists
from sqlalchemy import create_engine


DATABASE_URL = "mysql+pymysql://root:Phucka11%40@localhost:3306/bookstore_db"


engine = create_engine(DATABASE_URL)

class Base(DeclarativeBase):
    pass

SessionLocal = sessionmaker(bind=engine)

if not database_exists(DATABASE_URL):
    create_database(DATABASE_URL)


def get_db():
    db = SessionLocal()
    try:
        with db.begin():
            yield  db
    finally:
        db.close()