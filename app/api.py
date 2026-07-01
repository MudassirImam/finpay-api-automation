from fastapi import FastAPI, APIRouter

from app.routes.login import router as login_router
from app.routes.customer import router as customer_router

app = FastAPI(

    title="FinPay Banking API",

    description="""
Enterprise Banking REST APIs

- Customer Management
- Accounts
- Payments
- Beneficiaries
- Statements

""",

    version="1.0.0"
)

app.include_router(login_router)
app.include_router(customer_router)

customer_router = APIRouter(
    tags=["Customer"]
)

login_router = APIRouter(
    tags=["Authentication"]
)

@app.get("/")
def root():
    return {
        "application": "FinPay Banking API",
        "status": "Running"
    }
@app.get("/health")
def health():

    return {
        "status": "UP",
        "application": "FinPay Banking API",
        "version": "1.0.0"
    }
