import typer

from binance.exceptions import BinanceAPIException

from bot.client import BinanceFuturesClient
from bot.orders import OrderManager
from bot.validators import (
    validate_side,
    validate_order_type,
    validate_positive_number,
    validate_integer,
)
from bot.logging_config import setup_logger

setup_logger()

app = typer.Typer()


def print_order_response(response):

    print("\n===== ORDER RESPONSE =====")

    print(
        f"Order ID      : "
        f"{response.get('orderId')}"
    )

    print(
        f"Status        : "
        f"{response.get('status')}"
    )

    print(
        f"Executed Qty  : "
        f"{response.get('executedQty')}"
    )

    print(
        f"Avg Price     : "
        f"{response.get('avgPrice')}"
    )

    print("==========================\n")


@app.command()
def place_order(
    symbol: str,
    side: str,
    order_type: str,
    quantity: float,
    price: float = None,
    stop_price: float = None,
    slices: int = None,
    interval: int = None,
):
    try:

        symbol = symbol.upper()

        side = validate_side(side)

        order_type = validate_order_type(
            order_type
        )

        quantity = validate_positive_number(
            quantity,
            "Quantity",
        )

        client = (
            BinanceFuturesClient()
            .get_client()
        )

        manager = OrderManager(client)

        print("\n===== ORDER REQUEST =====")

        print(
            f"Symbol       : {symbol}"
        )
        print(
            f"Side         : {side}"
        )
        print(
            f"Type         : {order_type}"
        )
        print(
            f"Quantity     : {quantity}"
        )

        if price:
            print(
                f"Price        : {price}"
            )

        if stop_price:
            print(
                f"Stop Price   : {stop_price}"
            )

        print("=========================\n")

        if order_type == "MARKET":

            response = (
                manager.place_market_order(
                    symbol,
                    side,
                    quantity,
                )
            )

            print_order_response(
                response
            )

        elif order_type == "LIMIT":

            price = validate_positive_number(
                price,
                "Price",
            )

            response = (
                manager.place_limit_order(
                    symbol,
                    side,
                    quantity,
                    price,
                )
            )

            print_order_response(
                response
            )

        elif order_type == "STOP_LIMIT":

            price = validate_positive_number(
                price,
                "Price",
            )

            stop_price = (
                validate_positive_number(
                    stop_price,
                    "Stop Price",
                )
            )

            response = (
                manager.place_stop_limit_order(
                    symbol,
                    side,
                    quantity,
                    price,
                    stop_price,
                )
            )

            print_order_response(
                response
            )

        elif order_type == "TWAP":

            slices = validate_integer(
                slices,
                "Slices",
            )

            interval = validate_integer(
                interval,
                "Interval",
            )

            responses = (
                manager.place_twap_order(
                    symbol,
                    side,
                    quantity,
                    slices,
                    interval,
                )
            )

            print(
                "\n===== TWAP RESULT ====="
            )

            print(
                f"Orders Executed : "
                f"{len(responses)}"
            )

            print(
                f"Slice Quantity  : "
                f"{round(quantity/slices,3)}"
            )

            print(
                "=======================\n"
            )

        print(
            "✅ Order processed successfully"
        )

    except ValueError as e:

        print(
            f"\n❌ Validation Error: {e}"
        )

    except BinanceAPIException as e:

        print(
            f"\n❌ Binance Error: {e}"
        )

    except Exception as e:

        print(
            f"\n❌ Unexpected Error: {e}"
        )


if __name__ == "__main__":
    app()