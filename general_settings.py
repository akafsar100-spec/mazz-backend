from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter()

class GeneralSettings(BaseModel):
    hospital_name: str
    hospital_code: str
    address: str
    phone: str
    email: str
    language: str
    date_format: str
    timezone: str
    currency: str
    currency_symbol: str
    credit_limit: int
    time_format: str
    mobile_app_url: str
    primary_color: str
    secondary_color: str
    base_url: str
    file_upload_path: str


@router.post("/settings/general")
def save_settings(settings: GeneralSettings):
    return {
        "message": "Settings saved successfully",
        "data": settings
    }