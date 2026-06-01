import logging
import time

logger = logging.getLogger(__name__)


class OrderManager:

    def __init__(self, client):
        self.client = client

    def place_market_order(
        self,
        symbol,
        side,
        quantity
    ):
        try:
            logger.info(
                f"MARKET REQUEST | "
                f"{symbol} | {side} | {quantity}"
            )

            response = self.client.futures_create_order(
                symbol=symbol,
                side=side,
                type="MARKET",
                quantity=quantity,
            )

            logger.info(
                f"MARKET RESPONSE | {response}"
            )

            return response

        except Exception as e:
            logger.error(
                f"MARKET ERROR | {str(e)}"
            )
            raise

    def place_limit_order(
        self,
        symbol,
        side,
        quantity,
        price
    ):
        try:
            logger.info(
                f"LIMIT REQUEST | "
                f"{symbol} | {side} | "
                f"{quantity} | {price}"
            )

            response = self.client.futures_create_order(
                symbol=symbol,
                side=side,
                type="LIMIT",
                quantity=quantity,
                price=price,
                timeInForce="GTC",
            )

            logger.info(
                f"LIMIT RESPONSE | {response}"
            )

            return response

        except Exception as e:
            logger.error(
                f"LIMIT ERROR | {str(e)}"
            )
            raise

    def place_stop_limit_order(
        self,
        symbol,
        side,
        quantity,
        price,
        stop_price
    ):
        try:
            logger.info(
                f"STOP_LIMIT REQUEST | "
                f"{symbol} | {side} | "
                f"{quantity} | "
                f"price={price} | "
                f"stop={stop_price}"
            )

            response = self.client.futures_create_order(
                symbol=symbol,
                side=side,
                type="STOP",
                quantity=quantity,
                price=price,
                stopPrice=stop_price,
                timeInForce="GTC",
            )

            logger.info(
                f"STOP_LIMIT RESPONSE | {response}"
            )

            return response

        except Exception as e:
            logger.error(
                f"STOP_LIMIT ERROR | {str(e)}"
            )
            raise

    def place_twap_order(
        self,
        symbol,
        side,
        quantity,
        slices,
        interval
    ):
        try:

            responses = []

            slice_qty = round(
                quantity / slices,
                3
            )

            logger.info(
                f"TWAP STARTED | "
                f"symbol={symbol} | "
                f"side={side} | "
                f"quantity={quantity} | "
                f"slices={slices} | "
                f"interval={interval}"
            )

            for i in range(slices):

                response = (
                    self.client.futures_create_order(
                        symbol=symbol,
                        side=side,
                        type="MARKET",
                        quantity=slice_qty,
                    )
                )

                responses.append(response)

                logger.info(
                    f"TWAP SLICE "
                    f"{i + 1}/{slices} | "
                    f"{response}"
                )

                if i < slices - 1:
                    time.sleep(interval)

            logger.info(
                f"TWAP COMPLETED | "
                f"{len(responses)} orders executed"
            )

            return responses

        except Exception as e:
            logger.error(
                f"TWAP ERROR | {str(e)}"
            )
            raise