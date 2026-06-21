import os
import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("CRYPTOCOMPARE_API_KEY")

BASE_URL = "https://min-api.cryptocompare.com/data/price"

def get_crypto_price(symbol: str):
    headers = {
        "authorization": f"Apikey {API_KEY}"
    }

    params = {
        "fsym": symbol.upper(),
        "tsyms": "USD"
    }

    try:
        response = requests.get(
            BASE_URL,
            headers=headers,
            params=params,
            timeout=10
        )

        response.raise_for_status()

        return response.json()

    except requests.exceptions.RequestException as e:
        return {
            "error": str(e)
        }