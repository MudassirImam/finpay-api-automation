# We'll define every request/response model first.

from pydantic import BaseModel
from typing import Optional


class LoginRequest(BaseModel):
    username: str
    password: str


class Customer(BaseModel):
    full_name: str
    email: str
    phone: str


class Account(BaseModel):
    customer_id: int
    account_type: str
    opening_balance: float


class Beneficiary(BaseModel):
    customer_id: int
    beneficiary_name: str
    account_number: str
    bank_name: str


class Transfer(BaseModel):
    from_account: str
    to_account: str
    amount: float