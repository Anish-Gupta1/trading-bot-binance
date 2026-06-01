from bot.client import BinanceFuturesClient

client = BinanceFuturesClient().get_client()

balances = client.futures_account_balance()

for balance in balances:
    if balance["asset"] == "USDT":
        print(balance)