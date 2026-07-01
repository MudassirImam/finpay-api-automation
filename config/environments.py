import os

ENV = os.getenv("ENV", "dev")

BASE_URLS = {
    "dev": "http://127.0.0.1:8000",
    "qa": "https://qa.finpay.local",
    "uat": "https://uat.finpay.local"
}