from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter()

class User(BaseModel):
    username: str
    password: str


@router.post("/login")
def login(user: User):
    return {
        "username": user.username,
        "password": user.password,
        "message": "Login successful"
    }