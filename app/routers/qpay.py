from fastapi import APIRouter

router = APIRouter(prefix="/qpay", tags=["QPay"])

@router.get("/test")
def test_qpay():
    return {"message": "QPay test endpoint working!"}
