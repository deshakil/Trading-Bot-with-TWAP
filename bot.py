from binance import Client
from binance.exceptions import BinanceAPIException
import logging
import time

class BasicBot:
    def __init__(self, api_key, api_secret, testnet=True):
        self.client = Client(api_key, api_secret)

        if testnet:
            self.client.FUTURES_URL = "https://testnet.binancefuture.com/fapi"

        logging.info("Binance Futures Testnet client initialized")

    def place_market_order(self, symbol, side, quantity):
        try:
            order = self.client.futures_create_order(
                symbol=symbol,
                side=side,
                type="MARKET",
                quantity=quantity
            )
            logging.info(f"Market Order Placed: {order}")
            return order
        except BinanceAPIException as e:
            logging.error(e)
            return {"error": str(e)}

    def place_limit_order(self, symbol, side, quantity, price):
        try:
            order = self.client.futures_create_order(
                symbol=symbol,
                side=side,
                type="LIMIT",
                timeInForce="GTC",
                quantity=quantity,
                price=price
            )
            logging.info(f"Limit Order Placed: {order}")
            return order
        except BinanceAPIException as e:
            logging.error(e)
            return {"error": str(e)}

    # BONUS: Stop-Limit Order
    def place_stop_limit_order(self, symbol, side, quantity, stop_price, limit_price):
        try:
            order = self.client.futures_create_order(
                symbol=symbol,
                side=side,
                type="STOP",
                quantity=quantity,
                stopPrice=stop_price,
                price=limit_price,
                timeInForce="GTC"
            )
            logging.info(f"Stop-Limit Order Placed: {order}")
            return order
        except BinanceAPIException as e:
            logging.error(e)
            return {"error": str(e)}
        
    def get_position(self, symbol):
        positions = self.client.futures_position_information(symbol=symbol)
        return positions


    def get_order_status(self, symbol, order_id):
        return self.client.futures_get_order(
            symbol=symbol,
            orderId=order_id
        )
    
    def place_twap_order(self, symbol, side, total_quantity, slices, interval_sec):
        """
    TWAP Strategy:
    Splits total quantity into equal parts and places market orders over time
        """
        slice_qty = round(total_quantity / slices, 6)
        orders = []

        for i in range(slices):
            try:
                order = self.client.futures_create_order(
                    symbol=symbol,
                    side=side,
                    type="MARKET",
                    quantity=slice_qty
                )
                orders.append(order)
                time.sleep(interval_sec)
            except Exception as e:
                orders.append({"error": str(e)})
                break

        return orders

