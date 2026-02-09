from pexpect.screen import HT
from sqlmodel import select
from fastapi import APIRouter, Query, Header, Depends, status, HTTPException
from app.schema.customer import CustomerRequest, CustomersListResponse, CustomerResponse
from app.utils.query_params import standard_params
from app.models.engine import get_db
from app.models.database import Customer

customer_router = APIRouter(tags=["Customers"])

@customer_router.get(path="/customers", response_model=CustomersListResponse, status_code=status.HTTP_200_OK)
def get_customers(db=Depends(dependency=get_db), params=Depends(dependency=standard_params), authorization: str = Header(default=None)):
    if not authorization:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Missing authorization header")
    
    stmt = select(Customer)
    result = db.exec(stmt)
    customers = result.all()

    return {"data": customers, "limit": params["limit"]}

@customer_router.post(path="/customers", response_model=CustomerResponse, status_code=status.HTTP_201_CREATED)
def create_customer(body: CustomerRequest, db=Depends(dependency=get_db)):
    age: int = body.age
    fullname: str = body.fullname

    if age < 17:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="You must be at least 17 years old")
    elif age >= 100:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Sorry, You are to old")

    new_customer = Customer(fullname=fullname, age=age, address=body.address) 
    db.add(new_customer)
    db.commit()

    return{
        "message": "Success Create New Customer"
    }