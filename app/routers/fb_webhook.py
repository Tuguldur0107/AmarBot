from fastapi import APIRouter, Request, Response
import os

router = APIRouter(prefix="/webhook", tags=["Facebook Webhook"])

VERIFY_TOKEN = os.getenv("FB_VERIFY_TOKEN", "test-token")

@router.get("/fb")
async def verify(request: Request):
    token = request.query_params.get("hub.verify_token")
    challenge = request.query_params.get("hub.challenge")
    if token == VERIFY_TOKEN:
        return Response(content=challenge)
    return Response(status_code=403)

@router.post("/fb")
async def receive_message(request: Request):
    data = await request.json()
    print("🔹 Messenger event received:", data)
    return {"status": "ok"}
