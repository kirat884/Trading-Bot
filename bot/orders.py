from bot.client import BinanceClient
from bot.validators import validate_order


class OrderManager:
    def __init__(self):
        self.client = BinanceClient()

    def place_order(self, symbol, side, order_type, quantity, price=None):
        symbol, side, order_type = validate_order(
            symbol=symbol,
            side=side,
            order_type=order_type,
            quantity=quantity,
            price=price
        )

        order_data = {
            "symbol": symbol,
            "side": side,
            "type": order_type,
            "quantity": quantity,
            "newOrderRespType": "RESULT"
        }

        if order_type == "LIMIT":
            order_data["price"] = price
            order_data["timeInForce"] = "GTC"

        return self.client.signed_post("/fapi/v1/order", order_data)