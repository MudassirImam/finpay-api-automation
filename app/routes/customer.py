from fastapi import APIRouter
from app.models import Customer
from app import storage

router = APIRouter()


@router.post("/customer")
def create_customer(customer: Customer):

    customer_id = storage.next_customer_id

    storage.next_customer_id += 1

    storage.customers[customer_id] = {
    "customer_id": customer_id,
    "full_name": customer.full_name,
    "email": customer.email,
    "phone": customer.phone,
    "kyc_status": "Pending"
}

    return {
        "customer_id": customer_id,
        "message": "Customer created successfully"
    }


@router.get("/customer/{customer_id}")
def get_customer(customer_id: int):

    return {
  "customer_id":1001,
  "full_name":"John Smith",
  "email":"john@test.com",
  "phone":"9999999999",
  "kyc_status":"Pending"
}