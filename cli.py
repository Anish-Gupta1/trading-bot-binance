from bot.client import BinanceFuturesClient
from bot.orders import OrderManager

from bot.validators import (
    validate_positive_number,
    validate_integer,
)

from bot.logging_config import setup_logger

from questionary import select
from rich.console import Console
from rich.table import Table

console = Console()

setup_logger()


def print_order_response(response):
    table = Table(title="Order Response")

    table.add_column("Field")
    table.add_column("Value")

    fields = [
        "orderId",
        "status",
        "side",
        "type",
        "origQty",
    ]

    for field in fields:
        table.add_row(
            field,
            str(response.get(field))
        )

    console.print(table)


def show_balance(manager):
    assets = manager.get_assets()

    table = Table(title="Account Assets")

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
        console.print("[yellow]No Open Orders[/yellow]")
        return

    table = Table(title="Open Orders")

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
    positions = manager.get_active_positions()

    if not positions:
        console.print("[yellow]No Open Positions[/yellow]")
        return

    table = Table(title="Open Positions")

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

    orders = manager.get_order_history(symbol)

    table = Table(
        title=f"Order History ({symbol})"
    )

    table.add_column("Order ID")
    table.add_column("Type")
    table.add_column("Side")
    table.add_column("Status")
    table.add_column("Qty")

    for order in orders:
        table.add_row(
            str(order["orderId"]),
            order["type"],
            order["side"],
            order["status"],
            order["origQty"]
        )

    console.print(table)


def market_order(manager):
    symbol = manager.choose_symbol()

    side = select(
        "Select Side",
        choices=["BUY", "SELL"]
    ).ask()

    quantity = validate_positive_number(
        input("Quantity: "),
        "Quantity"
    )

    response = manager.place_market_order(
        symbol,
        side,
        quantity
    )

    print_order_response(response)


def limit_order(manager):
    symbol = manager.choose_symbol()

    side = select(
        "Select Side",
        choices=["BUY", "SELL"]
    ).ask()

    quantity = validate_positive_number(
        input("Quantity: "),
        "Quantity"
    )

    price = validate_positive_number(
        input("Price: "),
        "Price"
    )

    response = manager.place_limit_order(
        symbol,
        side,
        quantity,
        price
    )

    print_order_response(response)


def stop_limit_order(manager):
    symbol = manager.choose_symbol()

    side = select(
        "Select Side",
        choices=["BUY", "SELL"]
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

    response = manager.place_stop_limit_order(
        symbol,
        side,
        quantity,
        price,
        stop_price
    )

    print_order_response(response)


def twap_order(manager):
    symbol = manager.choose_symbol()

    side = select(
        "Select Side",
        choices=["BUY", "SELL"]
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

    responses = manager.place_twap_order(
        symbol,
        side,
        quantity,
        slices,
        interval
    )

    console.print(
        f"[green]TWAP Completed[/green]\n"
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

    manager = OrderManager(client)

    print_dashboard(manager)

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
                "Exit",
            ],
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

        except Exception as e:
            console.print(
                f"[red]Error:[/red] {e}"
            )


if __name__ == "__main__":
    main()