from bot.client import BinanceFuturesClient

client = BinanceFuturesClient().get_client()

symbol = input(
    "Enter Symbol (BTCUSDT): "
).strip().upper()

if not symbol:
    symbol = "BTCUSDT"

orders = client.futures_get_all_orders(
    symbol=symbol,
    limit=50
)

print("\n===== ORDER HISTORY =====\n")

for order in orders:

    print(
        f"Order ID: "
        f"{order['orderId']}"
    )

    print(
        f"Type: "
        f"{order['type']}"
    )

    print(
        f"Side: "
        f"{order['side']}"
    )

    print(
        f"Status: "
        f"{order['status']}"
    )

    print(
        f"Qty: "
        f"{order['origQty']}"
    )

    print("-" * 40)