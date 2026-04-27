from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter()

class User(BaseModel):
    username: str
    password: str

@router.post("/user/login")
def user_login(user: User):
    return {
        "username": user.username,
        "password": user.password,
        "message": "User Login successful"
    }