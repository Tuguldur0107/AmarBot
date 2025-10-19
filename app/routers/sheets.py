from fastapi import APIRouter

router = APIRouter(prefix="/sheet", tags=["Google Sheets"])

@router.get("/test")
def test_sheet():
    return {"message": "Google Sheets test endpoint working!"}
