from sqlalchemy import ForeignKey

from database import Base
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import Enum, CheckConstraint, NotNullable, String, Float

class Categories(Base):

    __tablename__ = "categories"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    name: Mapped[str] = mapped_column(String(250), nullable=False)

    books: Mapped[list["Books"]] = relationship(back_populates="categorie")


class Books(Base):

    __tablename__ = "books"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    category_id : Mapped[int] = mapped_column(ForeignKey("categories.id"), nullable=False)
    book_code: Mapped[str] = mapped_column(String(250), nullable=False)
    price: Mapped[float] = mapped_column(Float, nullable=True)

    categorie: Mapped["Categories"] = relationship(back_populates="books")