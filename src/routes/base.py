from fastapi import FastAPI, APIRouter

base_router = APIRouter()

@base_router.get("/")
async def health():
    return {"status": "ok"}

@base_router.get("/health")
async def health_check():
    return {"status": "healthy"}