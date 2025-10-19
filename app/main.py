from fastapi import FastAPI
from app.routers import fb_webhook, qpay, openai_bot, sheets

app = FastAPI(title="AmarBot API")

app.include_router(fb_webhook.router)
app.include_router(qpay.router)
app.include_router(openai_bot.router)
app.include_router(sheets.router)

@app.get("/")
def root():
    return {"message": "Hello from AmarBot backend!"}
