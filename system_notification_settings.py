from fastapi import APIRouter
from pydantic import BaseModel
from typing import List

router = APIRouter()

class SystemNotificationItem(BaseModel):
    event: str
    sms: bool
    email: bool
    mobile_app: bool

class SystemNotificationSettings(BaseModel):
    settings: List[SystemNotificationItem]

system_notification_db = {}

@router.post("/system-notification-settings")
def save_system_notification(data: SystemNotificationSettings):
    system_notification_db["data"] = data.dict()
    return {"message": "saved"}

@router.get("/system-notification-settings")
def get_system_notification():
    return system_notification_db