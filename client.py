from binance.client import Client
import os
from dotenv import load_dotenv

load_dotenv()

def get_client():
    try:
        client = Client(
            os.getenv("API_KEY"),
            os.getenv("API_SECRET")
        )

        client.FUTURES_URL = "https://demo-fapi.binance.com"

        return client

    except Exception:
        return None