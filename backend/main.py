from fastapi import FastAPI
from .routes import reading, patient, result

app = FastAPI(title="Urine Strip Analyzer API")

app.include_router(reading.router, prefix="/v1")
app.include_router(patient.router, prefix="/v1")
app.include_router(result.router, prefix="/v1")

@app.get("/")
def read_root():
    return {"status": "ok"}
