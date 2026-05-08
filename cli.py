import argparse
from bot.orders import OrderManager


def main():
    parser = argparse.ArgumentParser(description="Binance Futures Testnet Trading Bot")

    parser.add_argument("--symbol", required=True, help="Trading pair, example: BTCUSDT")
    parser.add_argument("--side", required=True, help="BUY or SELL")
    parser.add_argument("--type", required=True, help="MARKET or LIMIT")
    parser.add_argument("--quantity", required=True, type=float, help="Order quantity")
    parser.add_argument("--price", required=False, type=float, help="Required for LIMIT order")

    args = parser.parse_args()

    print("\n========== ORDER REQUEST SUMMARY ==========")
    print(f"Symbol: {args.symbol.upper()}")
    print(f"Side: {args.side.upper()}")
    print(f"Order Type: {args.type.upper()}")
    print(f"Quantity: {args.quantity}")
    print(f"Price: {args.price if args.price else 'Not required for MARKET'}")

    try:
        manager = OrderManager()
        response = manager.place_order(
            symbol=args.symbol,
            side=args.side,
            order_type=args.type,
            quantity=args.quantity,
            price=args.price
        )

        print("\n========== ORDER RESPONSE ==========")
        print(f"Order ID: {response.get('orderId')}")
        print(f"Status: {response.get('status')}")
        print(f"Executed Quantity: {response.get('executedQty')}")
        print(f"Average Price: {response.get('avgPrice', 'N/A')}")
        print("\nSUCCESS: Order placed successfully.")

    except Exception as error:
        print("\nFAILED: Order was not placed.")
        print(f"Error: {error}")


if __name__ == "__main__":
    main()