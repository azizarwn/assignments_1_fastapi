from uuid import UUID
from pydantic import BaseModel

class CustomerRequest(BaseModel):
    fullname: str
    age: int
    address: str | None = None

class CustomerResponse(BaseModel):
    id: UUID
    fullname: str
    age: int
    address: str | None = None

class CustomersListResponse(BaseModel):
    data: list[CustomerResponse]
    limit: int | None = None
