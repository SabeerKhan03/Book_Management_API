from sqlalchemy import Column, Integer, String, Identity

from database import Base


class Book(Base):
    __tablename__ = "books"  # represents the table books in pgadmin

    book_id = Column(
        Integer,
        Identity(always=True),
        primary_key=True
    )

    title = Column(
        String(100),
        nullable=False
    )

    category = Column(
        String(100),
        nullable=False
    )
