import argparse
from bot.orders import place_order
from bot.validators import validate
from bot.logging_config import setup_logger
from bot.exceptions import ValidationError, APIError

def main():
    setup_logger()

    parser = argparse.ArgumentParser(
        description="🚀 Binance Futures Testnet Trading Bot"
    )

    parser.add_argument("--symbol", required=True, help="e.g. BTCUSDT")
    parser.add_argument("--side", required=True, help="BUY or SELL")
    parser.add_argument("--type", required=True, help="MARKET or LIMIT")
    parser.add_argument("--quantity", required=True, help="Order quantity")
    parser.add_argument("--price", required=False, help="Required for LIMIT")

    args = parser.parse_args()

    try:
        validate(args.symbol, args.side, args.type, args.quantity, args.price)

        print("\n📌 Order Summary")
        print("----------------------------")
        print(f"Symbol   : {args.symbol}")
        print(f"Side     : {args.side}")
        print(f"Type     : {args.type}")
        print(f"Quantity : {args.quantity}")
        print(f"Price    : {args.price}")
        print("----------------------------")

        result = place_order(
            args.symbol,
            args.side,
            args.type,
            args.quantity,
            args.price
        )

        # ✅ Correct indentation here
        if "orderId" in result:
            print("\n✅ Order Processed")
        else:
            print("\n❌ Order Failed")

        print("----------------------------")
        for k, v in result.items():
            print(f"{k}: {v}")
        print("----------------------------")

    except ValidationError as ve:
        print(f"\n❌ Validation Error: {ve}")

    except APIError as ae:
        print(f"\n❌ API Error: {ae}")

    except Exception as e:
        print(f"\n❌ Unexpected Error: {e}")

if __name__ == "__main__":
    main()