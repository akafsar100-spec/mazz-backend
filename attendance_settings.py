from fastapi import APIRouter
from pydantic import BaseModel
from typing import List

router = APIRouter()

# ------------------------------
# Biometric Attendance Model
# ------------------------------
class BiometricSetting(BaseModel):
    biometric_enabled: bool
    devices: List[str]


# ------------------------------
# Attendance Role Model
# ------------------------------
class AttendanceRole(BaseModel):
    role: str
    present_entry_from: str
    present_entry_upto: str
    present_total_hour: str
    
    late_entry_from: str
    late_entry_upto: str
    late_total_hour: str
    
    halfday_entry_from: str
    halfday_entry_upto: str
    halfday_total_hour: str
    
    second_shift_entry_from: str
    second_shift_entry_upto: str
    second_shift_total_hour: str


# temporary DB
biometric_data = {}
attendance_data = {}


# Biometric API
@router.post("/biometric-setting")
def save_biometric(data: BiometricSetting):
    biometric_data["data"] = data
    return {
        "message": "Biometric Setting Saved",
        "data": data
    }


@router.get("/biometric-setting")
def get_biometric():
    return biometric_data


# Attendance API
@router.post("/attendance-setting")
def save_attendance(data: AttendanceRole):
    attendance_data["data"] = data
    return {
        "message": "Attendance Setting Saved",
        "data": data
    }


@router.get("/attendance-setting")
def get_attendance():
    return attendance_data