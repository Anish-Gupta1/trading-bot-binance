import os

from dotenv import load_dotenv
from binance.client import Client
from binance.exceptions import BinanceAPIException

load_dotenv()

API_KEY = os.getenv("BINANCE_API_KEY")
API_SECRET = os.getenv("BINANCE_API_SECRET")

try:
    client = Client(API_KEY, API_SECRET)


    client.FUTURES_URL = "https://testnet.binancefuture.com/fapi"

    account_info = client.futures_account()

    print("Connected ")
    print(f"Can Trade: {account_info.get('canTrade')}")

except BinanceAPIException as e:
    print(f" Binance API Error: {e}")

except Exception as e:
    print(f" Error: {e}")