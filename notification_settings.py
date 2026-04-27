from fastapi import APIRouter
from pydantic import BaseModel
from typing import List

router = APIRouter()

class NotificationItem(BaseModel):
    event: str
    email: bool
    sms: bool
    mobile_app: bool


class NotificationSettings(BaseModel):
    settings: List[NotificationItem]


notification_db = {}


@router.post("/notification-settings")
def save_notification(data: NotificationSettings):
    notification_db["data"] = data
    return {
        "message": "Notification saved",
        "data": data
    }


@router.get("/notification-settings")
def get_notification():
    return notification_db