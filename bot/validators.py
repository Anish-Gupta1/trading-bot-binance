VALID_SIDES = ["BUY", "SELL"]

VALID_ORDER_TYPES = [
    "MARKET",
    "LIMIT",
    "STOP_LIMIT",
    "TWAP",
]


def validate_side(side):
    side = side.upper()

    if side not in VALID_SIDES:
        raise ValueError(
            "Side must be BUY or SELL"
        )

    return side


def validate_order_type(order_type):
    order_type = order_type.upper()

    if order_type not in VALID_ORDER_TYPES:
        raise ValueError(
            f"Order type must be one of {VALID_ORDER_TYPES}"
        )

    return order_type


def validate_positive_number(value, field_name):
    value = float(value)

    if value <= 0:
        raise ValueError(
            f"{field_name} must be greater than 0"
        )

    return value


def validate_integer(value, field_name):
    value = int(value)

    if value <= 0:
        raise ValueError(
            f"{field_name} must be greater than 0"
        )

    return value