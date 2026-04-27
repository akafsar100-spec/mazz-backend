from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter()

class FrontCMSSettings(BaseModel):
    front_cms: bool
    online_appointment: bool
    sidebar: bool
    rtl_mode: bool
    news: bool
    complain: bool

    facebook_url: str
    twitter_url: str
    youtube_url: str
    google_plus_url: str
    linkedin_url: str
    instagram_url: str
    pinterest_url: str

    footer_text: str
    google_analytics: str
    theme: str


cms_db = {}


@router.post("/front-cms-settings")
def save_front_cms(data: FrontCMSSettings):
    cms_db["data"] = data
    return {
        "message": "Front CMS settings saved",
        "data": data
    }


@router.get("/front-cms-settings")
def get_front_cms():
    return cms_db