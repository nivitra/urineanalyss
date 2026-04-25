from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter()

class PatientPayload(BaseModel):
    name: str
    phone: str
    consent: bool

@router.post("/patient")
async def register_patient(payload: PatientPayload):
    return {"status": "success", "patient_id": "123"}
