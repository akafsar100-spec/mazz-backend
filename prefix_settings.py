from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter()

class PrefixSettings(BaseModel):
    ipd_no: str
    opd_no: str
    ipd_prescription: str
    opd_prescription: str
    appointment: str
    pharmacy_bill: str
    operation_reference_no: str
    blood_bank_bill: str
    ambulance_call_bill: str
    radiology_bill: str
    pathology_bill: str
    opd_checkup_id: str
    pharmacy_purchase_no: str
    transaction_id: str
    birth_record_reference_no: str
    death_record_reference_no: str


prefix_db = {}


@router.post("/prefix-settings")
def save_prefix(data: PrefixSettings):
    prefix_db["data"] = data
    return {
        "message": "Prefix settings saved",
        "data": data
    }


@router.get("/prefix-settings")
def get_prefix():
    return prefix_db