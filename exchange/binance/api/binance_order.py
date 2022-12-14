from exchange.binance import timestamp
from exchange.binance.api.binance import Binance


class BinanceOrder(Binance):
    """
    Binance orders.
    """
    @classmethod
    def order(cls, market, side, orderType, quantity, price=None, stopPrice=None, timeIF='GTC'):
        """
        Send in a new order.

        Parameters
        ----------
            market (str): market name.
            side (str): order side (either BUY or SELL).
            orderType (str): order execution type (MARKET, LIMIT, STOP_LIMIT).
            quantity (str): amount to trade.
            price (str): limit price of an order.
            stopPrice (str): stop price of an order.

        Returns
        ----------
            (int, dict)

        >>> 200 api response
            {
                "symbol": "BTCUSDT",
                "orderId": 28,
                "orderListId": -1, //Unless OCO, value will be -1
                "clientOrderId": "6gCrw2kRUAF9CvJDGP16IP",
                "transactTime": 1507725176595,
                "price": "0.00000000",
                "origQty": "10.00000000",
                "executedQty": "10.00000000",
                "cummulativeQuoteQty": "10.00000000",
                "status": "FILLED",
                "timeInForce": "GTC",
                "type": "MARKET",
                "side": "SELL",
                "strategyId": 1,               // This is only visible if the field was populated on order placement.
                "strategyType": 1000000        // This is only visible if the field was populated on order placement.
                "fills": [
                    {
                    "price": "4000.00000000",
                    "qty": "1.00000000",
                    "commission": "4.00000000",
                    "commissionAsset": "USDT",
                    "tradeId": 56
                    },...]
            }
        """
        inst = cls()
        inst._url = Binance.BASE_ENDPOINT + Binance.API + '/order'
        inst._method = 'POST'

        payload = 'symbol=' + market + '&side=' + side + '&type=' + orderType + '&quantity=' + quantity

        if orderType == 'LIMIT':
            payload = payload + '&timeInForce=' + timeIF + '&price=' + price
        elif orderType == 'STOP_LOSS_LIMIT':
            payload = payload + '&timeInForce=' + timeIF + '&price=' + price + '&stopPrice=' + stopPrice

        inst._payload = payload + '&timestamp=' + timestamp.create()
        inst._signature()

        return inst._submit()

    @classmethod
    def query(cls, market, clientOrderId):
        """
        Check an order's status.

        Parameters
        ----------
            market (str): market name.
            clientOrderId (str): order's client id.

        Returns
        ----------
            (int, dict)

        >>> 200 api response
            {
                "symbol": "LTCBTC",
                "orderId": 1,
                "orderListId": -1, //Unless OCO, value will be -1
                "clientOrderId": "myOrder1",
                "price": "0.1",
                "origQty": "1.0",
                "executedQty": "0.0",
                "cummulativeQuoteQty": "0.0",
                "status": "NEW",
                "timeInForce": "GTC",
                "type": "LIMIT",
                "side": "BUY",
                "stopPrice": "0.0",
                "icebergQty": "0.0",
                "time": 1499827319559,
                "updateTime": 1499827319559,
                "isWorking": true,
                "origQuoteOrderQty": "0.000000"
            }
        """
        inst = cls()
        inst._url = Binance.BASE_ENDPOINT + Binance.API + '/order'
        inst._method = 'GET'
        inst._payload = 'symbol=' + market + '&origClientOrderId=' + clientOrderId + '&timestamp=' + timestamp.create()
        inst._signature()

        return inst._submit()

    @classmethod
    def cancel(cls, market, clientOrderId):
        """
        Cancel an active order.

        Parameters
        ----------
            market (str): market name.
            clientOrderId (str): order's client id.

        Returns
        ----------
            (int, dict)

        >>> 200 api response
            {
                "symbol": "LTCBTC",
                "origClientOrderId": "myOrder1",
                "orderId": 4,
                "orderListId": -1, //Unless part of an OCO, the value will always be -1.
                "clientOrderId": "cancelMyOrder1",
                "price": "2.00000000",
                "origQty": "1.00000000",
                "executedQty": "0.00000000",
                "cummulativeQuoteQty": "0.00000000",
                "status": "CANCELED",
                "timeInForce": "GTC",
                "type": "LIMIT",
                "side": "BUY"
            }
        """
        inst = cls()
        inst._url = Binance.BASE_ENDPOINT + Binance.API + '/order'
        inst._method = 'DELETE'
        inst._payload = 'symbol=' + market + '&origClientOrderId=' + clientOrderId + '&timestamp=' + timestamp.create()
        inst._signature()

        return inst._submit()
