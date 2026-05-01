import argparse
from bot.client import get_client
from bot.orders import place_order
from bot.validators import validate_inputs
from bot.logging_config import setup_logger


def main():
    setup_logger()

    parser = argparse.ArgumentParser(
        description="CLI Trading Bot - Binance Futures Testnet (Mock)"
    )

    parser.add_argument("--symbol", required=True, help="Trading pair (e.g., BTCUSDT)")
    parser.add_argument("--side", required=True, help="BUY or SELL")
    parser.add_argument("--type", required=True, help="MARKET or LIMIT")
    parser.add_argument("--quantity", type=float, required=True, help="Order quantity")
    parser.add_argument("--price", type=float, help="Required for LIMIT orders")

    args = parser.parse_args()

    try:
        # Normalize input
        symbol = args.symbol.upper()
        side = args.side.upper()
        order_type = args.type.upper()

        # Validate inputs
        validate_inputs(symbol, side, order_type, args.quantity, args.price)

        # Show order summary
        print("\n📌 Order Summary")
        print(f"Symbol: {symbol}")
        print(f"Side: {side}")
        print(f"Type: {order_type}")
        print(f"Quantity: {args.quantity}")
        if order_type == "LIMIT":
            print(f"Price: {args.price}")

        # Get client (mock)
        client = get_client()

        # Place order
        order = place_order(
            client,
            symbol,
            side,
            order_type,
            args.quantity,
            args.price
        )

        # Format status
        status = order.get("status")
        display_status = "SUCCESS" if status == "FILLED" else status

        # Output result
        print("\n✅ ORDER EXECUTED")
        print(f"Order ID: {order.get('orderId')}")
        print(f"Status: {display_status}")
        print(f"Executed Qty: {order.get('executedQty')}")
        print(f"Avg Price: {order.get('avgPrice')}")

    except Exception as e:
        print("\n❌ ERROR OCCURRED")
        print(str(e))


if __name__ == "__main__":
    main()