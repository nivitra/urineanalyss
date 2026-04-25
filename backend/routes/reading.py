from fastapi import APIRouter
from pydantic import BaseModel
from typing import List

router = APIRouter()

class ReadingPayload(BaseModel):
    device_id: str
    timestamp: float
    nonce: str
    normalized_reads: List[float]
    lot_id: str
    temp: float
    signature: str

@router.post("/reading")
async def ingest_reading(payload: ReadingPayload):
    # Process reading and trigger ML worker
    return {"status": "success", "message": "Reading ingested"}
