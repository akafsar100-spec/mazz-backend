from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter()

class EmailSettings(BaseModel):
    email_engine: str
    smtp_username: str
    smtp_password: str
    smtp_server: str
    smtp_port: int
    smtp_security: str
    smtp_auth: str


email_db = {}


@router.post("/email-settings")
def save_email(data: EmailSettings):
    email_db["data"] = data
    return {
        "message": "Email settings saved",
        "data": data
    }


@router.get("/email-settings")
def get_email():
    return email_db