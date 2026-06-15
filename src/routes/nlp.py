from fastapi import APIRouter

nlp_router = APIRouter()

@nlp_router.get("/nlp")
async def nlp_endpoint():
    return {"nlp": "natural language processing"}