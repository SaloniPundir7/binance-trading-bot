from bot.client import get_client

client = get_client()


def place_market_order(symbol, side, quantity):
    try:
        order = client.futures_create_order(
            symbol=symbol,
            side=side,
            type="MARKET",
            quantity=quantity
        )

        return order

    except Exception as e:
        print(f"Error placing market order: {e}")
        return None


def place_limit_order(symbol, side, quantity, price):
    try:
        order = client.futures_create_order(
            symbol=symbol,
            side=side,
            type="LIMIT",
            quantity=quantity,
            price=price,
            timeInForce="GTC"   # Good Till Cancelled
        )

        return order

    except Exception as e:
        print(f"Error placing limit order: {e}")
        return None
    
if __name__ == "__main__":
    print("Testing market order...")

    result = place_market_order("BTCUSDT", "BUY", 0.001)

    print(result)