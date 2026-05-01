import logging
import random

def place_order(client, symbol, side, order_type, quantity, price=None):
    logging.info(f"Order Request: {symbol} {side} {order_type} {quantity} {price}")

    # Mock response (simulate Binance)
    order = {
        "orderId": random.randint(100000, 999999),
        "status": "FILLED",
        "executedQty": quantity,
        "avgPrice": price if price else "market_price"
    }

    logging.info(f"Order Response: {order}")
    return order