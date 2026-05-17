from fastapi import APIRouter

data_router = APIRouter()

@data_router.get("/data")
async def get_data():
    return {"data": "sample data"}