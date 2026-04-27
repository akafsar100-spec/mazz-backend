from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import List
from uuid import uuid4

router = APIRouter(prefix="/bedtype", tags=["Bed Type"])

class BedType(BaseModel):
    id: str | None = None
    purpose: str

bed_types: List[BedType] = []


# GET list
@router.get("/")
def get_bed_types():
    return bed_types


# POST add
@router.post("/")
def add_bed_type(data: BedType):
    data.id = str(uuid4())
    bed_types.append(data)
    return data


# PUT edit
@router.put("/{id}")
def update_bed_type(id: str, data: BedType):
    for i, bt in enumerate(bed_types):
        if bt.id == id:
            data.id = id
            bed_types[i] = data
            return data
    raise HTTPException(status_code=404, detail="Bed type not found")


# DELETE
@router.delete("/{id}")
def delete_bed_type(id: str):
    for i, bt in enumerate(bed_types):
        if bt.id == id:
            bed_types.pop(i)
            return {"message": "Deleted"}
    raise HTTPException(status_code=404, detail="Bed type not found")