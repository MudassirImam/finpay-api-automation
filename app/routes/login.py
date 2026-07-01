from fastapi import APIRouter
from app.models import LoginRequest

router = APIRouter()


@router.post("/login")
def login(request: LoginRequest):

    if request.username == "admin" and request.password == "admin123":
        return {
  "access_token": "demo-token",
  "token_type": "Bearer",
  "expires_in": 3600
}

    return {
        "message": "Invalid credentials"
    }

# Later we'll replace it with JWT without changing the API contract.