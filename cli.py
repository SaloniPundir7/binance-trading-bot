from bot.orders import place_market_order, place_limit_order
from bot.validators import (
    validate_symbol,
    validate_side,
    validate_order_type,
    validate_quantity
)
from bot.logging_config import logger


def main():
    print("=== Binance Trading Bot ===")

    try:
        symbol = validate_symbol(input("Enter symbol (e.g., BTCUSDT): "))
        side = validate_side(input("Enter side (BUY/SELL): "))
        order_type = validate_order_type(input("Enter order type (MARKET/LIMIT): "))
        quantity = validate_quantity(float(input("Enter quantity: ")))

        if order_type == "MARKET":
            result = place_market_order(symbol, side, quantity)

        elif order_type == "LIMIT":
            price = float(input("Enter price: "))
            result = place_limit_order(symbol, side, quantity, price)

        print("\n=== Order Summary ===")

        if result:
            print(f"Order ID: {result.get('orderId')}")
            print(f"Status: {result.get('status')}")
            print(f"Symbol: {result.get('symbol')}")
            print(f"Executed Qty: {result.get('executedQty')}")

            logger.info(f"Order successful: {result}")

        else:
            print("Order failed")
            logger.error("Order failed")

    except Exception as e:
        print(f"Error: {e}")
        logger.error(f"Error occurred: {e}")


if __name__ == "__main__":
    main()