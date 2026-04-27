from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import List
from uuid import uuid4

router = APIRouter(prefix="/bed", tags=["Bed"])

class Bed(BaseModel):
    id: str | None = None
    name: str
    bed_type: str
    bed_group: str
    floor: str
    used: bool = False

beds: List[Bed] = []

# Get list
@router.get("/")
def get_beds():
    return beds

# Add
@router.post("/")
def add_bed(bed: Bed):
    bed.id = str(uuid4())
    beds.append(bed)
    return bed

# Edit
@router.put("/{bed_id}")
def update_bed(bed_id: str, updated: Bed):
    for i, b in enumerate(beds):
        if b.id == bed_id:
            updated.id = bed_id
            beds[i] = updated
            return updated
    raise HTTPException(status_code=404, detail="Bed not found")

# Delete
@router.delete("/{bed_id}")
def delete_bed(bed_id: str):
    for i, b in enumerate(beds):
        if b.id == bed_id:
            beds.pop(i)
            return {"message": "Deleted"}
    raise HTTPException(status_code=404, detail="Bed not found")