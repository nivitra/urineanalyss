from fastapi import APIRouter

router = APIRouter()

@router.get("/result/{result_id}")
async def get_result(result_id: str):
    return {"result_id": result_id, "status": "processing"}
