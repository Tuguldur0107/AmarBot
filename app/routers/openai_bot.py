from fastapi import APIRouter

router = APIRouter(prefix="/openai", tags=["OpenAI"])

@router.get("/test")
def test_openai():
    return {"message": "OpenAI test endpoint working!"}
