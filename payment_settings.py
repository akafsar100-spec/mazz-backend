from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter()

class PaymentSettings(BaseModel):
    gateway: str
    username: str
    password: str
    signature: str
    processing_type: str
    amount: float


payment_db = {}


@router.post("/payment-settings")
def save_payment(data: PaymentSettings):
    payment_db["data"] = data
    return {
        "message": "Payment settings saved",
        "data": data
    }


@router.get("/payment-settings")
def get_payment():
    return payment_db