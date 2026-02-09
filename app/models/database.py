from sqlmodel import SQLModel, Field
import uuid

# class ini dianggap sebagai sebua table
# setiap table memerlukan primary_key sebagai sebuah index
class Customer(SQLModel, table=True):
    id: uuid.UUID = Field(primary_key=True, default_factory=uuid.uuid4)
    fullname: str = Field(default="customer")
    age: int = Field(default=17)
    address: str = Field(default="Indonesia")

class Book(SQLModel, table=True):
    id: uuid.UUID = Field(primary_key=True, default_factory=uuid.uuid4)
    title: str = Field(default="title")
    author: str = Field(default="author")
    page: int = Field(default=1)
    is_bestseller: bool = Field(default=False)

