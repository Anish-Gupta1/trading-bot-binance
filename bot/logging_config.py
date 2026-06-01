import logging
import os


LOG_DIR = "logs"

os.makedirs(LOG_DIR, exist_ok=True)


def get_logger(name, filename):
    logger = logging.getLogger(name)

    if logger.handlers:
        return logger

    logger.setLevel(logging.INFO)

    handler = logging.FileHandler(
        os.path.join(LOG_DIR, filename)
    )

    formatter = logging.Formatter(
        "%(asctime)s | %(levelname)s | %(message)s"
    )

    handler.setFormatter(formatter)

    logger.addHandler(handler)

    return logger


market_logger = get_logger(
    "market",
    "market_order.log"
)

limit_logger = get_logger(
    "limit",
    "limit_order.log"
)

stop_limit_logger = get_logger(
    "stop_limit",
    "stop_limit_order.log"
)

twap_logger = get_logger(
    "twap",
    "twap_order.log"
)

error_logger = get_logger(
    "error",
    "error.log"
)


def setup_logger():
    pass