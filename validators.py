from bot.exceptions import ValidationError

def validate(symbol, side, order_type, quantity, price):
    if not symbol:
        raise ValidationError("Symbol is required")

    if side not in ["BUY", "SELL"]:
        raise ValidationError("Side must be BUY or SELL")

    if order_type not in ["MARKET", "LIMIT"]:
        raise ValidationError("Order type must be MARKET or LIMIT")

    if float(quantity) <= 0:
        raise ValidationError("Quantity must be > 0")

    if order_type == "LIMIT":
        if price is None or float(price) <= 0:
            raise ValidationError("LIMIT order requires valid price")