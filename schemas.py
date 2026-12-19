from pydantic import BaseModel, ConfigDict

# Data accepted when creating a book
class BookCreate(BaseModel):
    title: str
    category: str


# Data returned by the API
class BookResponse(BaseModel):
    book_id: int
    title: str
    category: str

    model_config = ConfigDict(from_attributes=True)