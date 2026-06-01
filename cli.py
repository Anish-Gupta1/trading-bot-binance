# cli.py

from bot.client import BinanceFuturesClient
from bot.orders import OrderManager

from bot.validators import (
    validate_positive_number,
    validate_integer,
)
from bot.logging_config import (
    setup_logger,
    market_logger,
    limit_logger,
    stop_limit_logger,
    twap_logger,
    error_logger,
)
from binance.exceptions import BinanceAPIException

from questionary import select

from rich.console import Console
from rich.table import Table

console = Console()

setup_logger()


def print_order_request(
    symbol,
    side,
    order_type,
    quantity,
    price=None,
    stop_price=None
):
    table = Table(
        title="Order Request Summary"
    )

    table.add_column("Field")
    table.add_column("Value")

    table.add_row("Symbol", symbol)
    table.add_row("Side", side)
    table.add_row("Order Type", order_type)
    table.add_row("Quantity", str(quantity))

    if price is not None:
        table.add_row(
            "Price",
            str(price)
        )

    if stop_price is not None:
        table.add_row(
            "Stop Price",
            str(stop_price)
        )

    console.print(table)


def print_order_response(response):
    table = Table(
        title="Order Response"
    )

    table.add_column("Field")
    table.add_column("Value")

    fields = [
        "orderId",
        "status",
        "executedQty",
        "avgPrice"
    ]

    for field in fields:
        table.add_row(
            field,
            str(
                response.get(
                    field,
                    "N/A"
                )
            )
        )

    console.print(table)


def show_balance(manager):
    assets = manager.get_assets()

    table = Table(
        title="Account Assets"
    )

    table.add_column("Asset")
    table.add_column("Balance")

    for asset in assets:
        table.add_row(
            asset["asset"],
            asset["balance"]
        )

    console.print(table)


def show_open_orders(manager):
    orders = manager.get_open_orders()

    if not orders:
        console.print(
            "[yellow]No Open Orders[/yellow]"
        )
        return

    table = Table(
        title="Open Orders"
    )

    table.add_column("Order ID")
    table.add_column("Symbol")
    table.add_column("Type")
    table.add_column("Status")

    for order in orders:
        table.add_row(
            str(order["orderId"]),
            order["symbol"],
            order["type"],
            order["status"]
        )

    console.print(table)


def show_positions(manager):
    positions = (
        manager.get_active_positions()
    )

    if not positions:
        console.print(
            "[yellow]No Open Positions[/yellow]"
        )
        return

    table = Table(
        title="Open Positions"
    )

    table.add_column("Symbol")
    table.add_column("Amount")
    table.add_column("Entry Price")

    for position in positions:
        table.add_row(
            position["symbol"],
            position["positionAmt"],
            position["entryPrice"]
        )

    console.print(table)


def show_order_history(manager):
    symbol = manager.choose_symbol()

    orders = manager.get_order_history(
        symbol
    )

    table = Table(
        title=f"Order History ({symbol})"
    )

    table.add_column("Order ID")
    table.add_column("Side")
    table.add_column("Type")
    table.add_column("Status")
    table.add_column("Qty")
    table.add_column("Price")

    for order in orders:
        table.add_row(
            str(order["orderId"]),
            order["side"],
            order["type"],
            order["status"],
            order["origQty"],
            str(order["price"])
        )

    console.print(table)


def market_order(manager):
    symbol = manager.choose_symbol()

    side = select(
        "Select Side",
        choices=[
            "BUY",
            "SELL"
        ]
    ).ask()

    quantity = validate_positive_number(
        input("Quantity: "),
        "Quantity"
    )

    print_order_request(
        symbol,
        side,
        "MARKET",
        quantity
    )
    market_logger.info(
        f"""
    REQUEST
    Symbol={symbol}
    Side={side}
    Quantity={quantity}
    """
    )

    response = (
        manager.place_market_order(
            symbol,
            side,
            quantity
        )
    )
    
    market_logger.info(
        f"""
    RESPONSE
    OrderId={response.get('orderId')}
    Status={response.get('status')}
    ExecutedQty={response.get('executedQty')}
    AvgPrice={response.get('avgPrice')}
    """
    )

    print_order_response(
        response
    )

    console.print(
        "[green]✓ Order placed successfully[/green]"
    )


def limit_order(manager):
    symbol = manager.choose_symbol()

    side = select(
        "Select Side",
        choices=[
            "BUY",
            "SELL"
        ]
    ).ask()

    quantity = validate_positive_number(
        input("Quantity: "),
        "Quantity"
    )

    price = validate_positive_number(
        input("Price: "),
        "Price"
    )

    print_order_request(
        symbol,
        side,
        "LIMIT",
        quantity,
        price=price
    )

    limit_logger.info(
        f"""
    REQUEST
    Symbol={symbol}
    Side={side}
    Quantity={quantity}
    Price={price}
    """ 
    )

    response = (
        manager.place_limit_order(
            symbol,
            side,
            quantity,
            price
        )
    )

    limit_logger.info(
        f"""
    RESPONSE
    OrderId={response.get('orderId')}
    Status={response.get('status')}
    ExecutedQty={response.get('executedQty')}
    AvgPrice={response.get('avgPrice')}
    """
    )


    print_order_response(
        response
    )

    console.print(
        "[green]✓ Order placed successfully[/green]"
    )


def stop_limit_order(manager):
    symbol = manager.choose_symbol()

    side = select(
        "Select Side",
        choices=[
            "BUY",
            "SELL"
        ]
    ).ask()

    quantity = validate_positive_number(
        input("Quantity: "),
        "Quantity"
    )

    price = validate_positive_number(
        input("Limit Price: "),
        "Price"
    )

    stop_price = validate_positive_number(
        input("Stop Price: "),
        "Stop Price"
    )

    print_order_request(
        symbol,
        side,
        "STOP_LIMIT",
        quantity,
        price=price,
        stop_price=stop_price
    )

    stop_limit_logger.info(
        f"""
    REQUEST
    Symbol={symbol}
    Side={side}
    Quantity={quantity}
    Price={price}
    StopPrice={stop_price}
    """
    )

    response = (
        manager.place_stop_limit_order(
            symbol,
            side,
            quantity,
            price,
            stop_price
        )
    )

    stop_limit_logger.info(
        f"""
    RESPONSE
    OrderId={response.get('orderId')}
    Status={response.get('status')}
    ExecutedQty={response.get('executedQty')}
    """
    )

    print_order_response(
        response
    )

    console.print(
        "[green]✓ Order placed successfully[/green]"
    )


def twap_order(manager):
    symbol = manager.choose_symbol()

    side = select(
        "Select Side",
        choices=[
            "BUY",
            "SELL"
        ]
    ).ask()

    quantity = validate_positive_number(
        input("Quantity: "),
        "Quantity"
    )

    slices = validate_integer(
        input("Slices: "),
        "Slices"
    )

    interval = validate_integer(
        input("Interval (seconds): "),
        "Interval"
    )

    print_order_request(
        symbol,
        side,
        "TWAP",
        quantity
    )

    twap_logger.info(
        f"""
    REQUEST
    Symbol={symbol}
    Side={side}
    Quantity={quantity}
    Slices={slices}
    Interval={interval}
    """
    )

    responses = (
        manager.place_twap_order(
            symbol,
            side,
            quantity,
            slices,
            interval
        )
    )

    for order in responses:
        twap_logger.info(
            f"""
    SLICE RESPONSE
    OrderId={order.get('orderId')}
    Status={order.get('status')}
    ExecutedQty={order.get('executedQty')}
    AvgPrice={order.get('avgPrice')}
    """
        )
    twap_logger.info(
    f"TWAP COMPLETED | Orders Executed={len(responses)}"
    
    )
    console.print(
        f"[green]✓ TWAP Completed[/green]\n"
        f"Orders Executed: {len(responses)}"
    )


def print_dashboard(manager):
    console.print(
        "\n[bold green]Connected Successfully[/bold green]"
    )

    assets = manager.get_assets()

    for asset in assets:
        if asset["asset"] == "USDT":
            console.print(
                f"USDT Balance: "
                f"{asset['balance']}"
            )
            break


def main():
    client = (
        BinanceFuturesClient()
        .get_client()
    )

    manager = OrderManager(
        client
    )

    print_dashboard(
        manager
    )

    while True:
        choice = select(
            "Choose Action",
            choices=[
                "Market Order",
                "Limit Order",
                "Stop Limit Order",
                "TWAP Order",
                "View Balance",
                "View Open Orders",
                "View Positions",
                "View Order History",
                "Exit"
            ]
        ).ask()

        try:
            if choice == "Market Order":
                market_order(manager)

            elif choice == "Limit Order":
                limit_order(manager)

            elif choice == "Stop Limit Order":
                stop_limit_order(manager)

            elif choice == "TWAP Order":
                twap_order(manager)

            elif choice == "View Balance":
                show_balance(manager)

            elif choice == "View Open Orders":
                show_open_orders(manager)

            elif choice == "View Positions":
                show_positions(manager)

            elif choice == "View Order History":
                show_order_history(manager)

            elif choice == "Exit":
                console.print(
                    "[bold red]Goodbye![/bold red]"
                )
                break

        except ValueError as e:

            error_logger.error(
                f"VALIDATION ERROR | {e}",
                exc_info=True
            )

            console.print(
                f"[red]Validation Error:[/red] {e}"
            )

        except BinanceAPIException as e:

            error_logger.error(
                f"BINANCE API ERROR | {e}",
                exc_info=True
            )

            console.print(
                f"[red]Binance API Error:[/red] {e}"
            )

        except ConnectionError as e:

            error_logger.error(
                f"NETWORK ERROR | {e}",
                exc_info=True
            )

            console.print(
                f"[red]Network Error:[/red] {e}"
            )

        except Exception as e:

            error_logger.exception(
                f"UNEXPECTED ERROR | {e}"
            )

            console.print(
                f"[red]Unexpected Error:[/red] {e}"
            )


if __name__ == "__main__":
    main()