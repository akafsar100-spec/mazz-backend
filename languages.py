# languages.py

from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter()


class Language(BaseModel):
    language: str
    short_code: str
    country_code: str
    status: str
    active: bool
    is_rtl: bool


languages_db = [
    {
        "id": 1,
        "language": "English",
        "short_code": "en",
        "country_code": "us",
        "status": "Active",
        "active": True,
        "is_rtl": False
    }
]


@router.get("/languages")
def get_languages():
    return languages_db


@router.post("/languages")
def add_language(data: Language):
    new_language = {
        "id": len(languages_db) + 1,
        "language": data.language,
        "short_code": data.short_code,
        "country_code": data.country_code,
        "status": data.status,
        "active": data.active,
        "is_rtl": data.is_rtl
    }

    languages_db.append(new_language)

    return {
        "message": "Language Added Successfully",
        "data": new_language
    }


@router.delete("/languages/{language_id}")
def delete_language(language_id: int):
    for lang in languages_db:
        if lang["id"] == language_id:
            languages_db.remove(lang)
            return {"message": "Language Deleted Successfully"}

    return {"message": "Language Not Found"}