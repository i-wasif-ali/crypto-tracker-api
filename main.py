from fastapi import FastAPI
from dotenv import load_dotenv
import os

from services.crypto_service import get_crypto_price

load_dotenv()

app = FastAPI(
    title=os.getenv("APP_NAME", "Crypto Tracker API"),
    version=os.getenv("APP_VERSION", "1.0.0")
)

@app.get("/")
def home():
    return {
        "message": "Crypto Tracker API is running"
    }

@app.get("/crypto/{symbol}")
def crypto_price(symbol: str):
    return {
        "symbol": symbol.upper(),
        "data": get_crypto_price(symbol)
    }