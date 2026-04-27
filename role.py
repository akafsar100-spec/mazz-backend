# role.py

from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter()


class Role(BaseModel):
    name: str


# sample data
roles_db = [
    {"id": 1, "name": "Admin", "type": "System"},
    {"id": 2, "name": "Doctor", "type": "System"},
    {"id": 3, "name": "Nurse", "type": "System"}
]


@router.get("/roles")
def get_roles():
    return roles_db


@router.post("/roles")
def add_role(data: Role):
    new_role = {
        "id": len(roles_db) + 1,
        "name": data.name,
        "type": "System"
    }

    roles_db.append(new_role)

    return {
        "message": "Role Added Successfully",
        "data": new_role
    }


@router.delete("/roles/{role_id}")
def delete_role(role_id: int):
    for role in roles_db:
        if role["id"] == role_id:
            roles_db.remove(role)
            return {"message": "Role Deleted Successfully"}

    return {"message": "Role Not Found"}