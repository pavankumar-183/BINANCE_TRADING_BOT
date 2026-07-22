import os
from dotenv import load_dotenv
from binance.client import Client

load_dotenv()

API_KEY = os.getenv("BINANCE_API_KEY")
API_SECRET = os.getenv("BINANCE_SECRET_KEY")


def get_client():
    if not API_KEY or not API_SECRET:
        raise ValueError(
            "Binance API credentials not found. Check your .env file."
        )

    client = Client(
        api_key=API_KEY,
        api_secret=API_SECRET,
        testnet=True,
    )

    return client