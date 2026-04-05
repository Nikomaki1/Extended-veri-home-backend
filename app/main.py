from fastapi import FastAPI
from app.routers.compliance import router as compliance_router

app = FastAPI()

app.include_router(compliance_router)

@app.get("/")
def read_root():
    return {"status": "VeriHome System Online"}
