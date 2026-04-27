from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter()

class SMSSettings(BaseModel):
    provider: str
    username: str
    password: str
    api_key: str
    status: str


sms_db = {}


@router.post("/sms-settings")
def save_sms(data: SMSSettings):
    sms_db["data"] = data
    return {
        "message": "SMS settings saved",
        "data": data
    }


@router.get("/sms-settings")
def get_sms():
    return sms_db