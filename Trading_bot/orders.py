from binance.exceptions import BinanceAPIException
from Trading_bot.client import get_client
from Trading_bot.logging_config import logger
from Trading_bot.vaildators import (
    validate_symbol,
    validate_side,
    validate_order_type,
    validate_quantity,
    validate_price,
)


def place_order(symbol, side, order_type, quantity, price=None):
    symbol = validate_symbol(symbol)
    side = validate_side(side)
    order_type = validate_order_type(order_type)
    quantity = validate_quantity(quantity)

    client = get_client()

    try:
        logger.info(
            f"Order Request | Symbol={symbol} | "
            f"Side={side} | "
            f"Type={order_type} | "
            f"Quantity={quantity}"
            + (f" | Price={price}" if order_type == "LIMIT" else "")
        )

        order_data = {
            "symbol": symbol,
            "side": side,
            "type": order_type,
            "quantity": quantity,
        }

        if order_type == "LIMIT":
            price = validate_price(price)
            order_data["price"] = price
            order_data["timeInForce"] = "GTC"

        order = client.futures_create_order(**order_data)

        logger.info(
            f"Order Response | "
            f"OrderId={order.get('orderId')} | "
            f"Status={order.get('status')} | "
            f"ExecutedQty={order.get('executedQty')} | "
            f"AvgPrice={order.get('avgPrice', 'N/A')}"
        )

        return order

    except BinanceAPIException as e:
        logger.error(f"Binance API Error: {e}")
        raise RuntimeError(f"Failed to place order: {e}") from e

    except (ConnectionError, TimeoutError) as e:
        logger.error(f"Network Error: {e}")
        raise RuntimeError(f"Network error: {e}") from e

    except Exception as e:
        logger.error(f"Unexpected Error: {e}")
        raise RuntimeError(f"Unexpected error: {e}") from e


def get_order(symbol, order_id):
    symbol = validate_symbol(symbol)

    client = get_client()

    try:
        return client.futures_get_order(
            symbol=symbol,
            orderId=order_id,
        )

    except BinanceAPIException as e:
        logger.error(f"Failed to fetch order: {e}")
        raise RuntimeError(f"Failed to fetch order: {e}") from e


def cancel_order(symbol, order_id):
    symbol = validate_symbol(symbol)

    client = get_client()

    try:
        return client.futures_cancel_order(
            symbol=symbol,
            orderId=order_id,
        )

    except BinanceAPIException as e:
        logger.error(f"Failed to cancel order: {e}")
        raise RuntimeError(f"Failed to cancel order: {e}") from e


def get_open_orders(symbol=None):
    client = get_client()

    try:
        if symbol:
            symbol = validate_symbol(symbol)
            return client.futures_get_open_orders(symbol=symbol)

        return client.futures_get_open_orders()

    except BinanceAPIException as e:
        logger.error(f"Failed to fetch open orders: {e}")
        raise RuntimeError(f"Failed to fetch open orders: {e}") from e


def get_position_information(symbol=None):
    client = get_client()

    try:
        if symbol:
            symbol = validate_symbol(symbol)
            return client.futures_position_information(symbol=symbol)

        return client.futures_position_information()

    except BinanceAPIException as e:
        logger.error(f"Failed to fetch position information: {e}")
        raise RuntimeError(f"Failed to fetch position information: {e}") from e