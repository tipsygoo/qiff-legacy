from exchange.binance import timestamp
from exchange.binance.api.binance import Binance


class BinanceOco(Binance):
    """
    Binance oco orders.
    """
    @classmethod
    def oco(cls, market, side, quantity, price, stopPrice, stopLimitPrice, timeIF='GTC'):
        """
        Send in a new OCO.

        Parameters
        ----------
            market (str): market name.
            side (str): order side (either BUY or SELL).
            quantity (str): original quantity to be traded.
            price (str):  price for limit order (target price).
            stopPrice (str): stop price for stop limit order.
            stopLimitPrice (str): limit price for stop limit order.

        Returns
        ----------
            (int, dict)

        >>> 200 api response
           {
            "orderListId": 0,
            "contingencyType": "OCO",
            "listStatusType": "EXEC_STARTED",
            "listOrderStatus": "EXECUTING",
            "listClientOrderId": "JYVpp3F0f5CAG15DhtrqLp",
            "transactionTime": 1563417480525,
            "symbol": "LTCBTC",
            "orders": [
                {
                "symbol": "LTCBTC",
                "orderId": 2,
                "clientOrderId": "Kk7sqHb9J6mJWTMDVW7Vos"
                },
                {
                "symbol": "LTCBTC",
                "orderId": 3,
                "clientOrderId": "xTXKaGYd4bluPVp78IVRvl"
                }
            ],
            "orderReports": [
                {
                "symbol": "LTCBTC",
                "orderId": 2,
                "orderListId": 0,
                "clientOrderId": "Kk7sqHb9J6mJWTMDVW7Vos",
                "transactTime": 1563417480525,
                "price": "0.000000",
                "origQty": "0.624363",
                "executedQty": "0.000000",
                "cummulativeQuoteQty": "0.000000",
                "status": "NEW",
                "timeInForce": "GTC",
                "type": "STOP_LOSS",
                "side": "BUY",
                "stopPrice": "0.960664"
                },
                {
                "symbol": "LTCBTC",
                "orderId": 3,
                "orderListId": 0,
                "clientOrderId": "xTXKaGYd4bluPVp78IVRvl",
                "transactTime": 1563417480525,
                "price": "0.036435",
                "origQty": "0.624363",
                "executedQty": "0.000000",
                "cummulativeQuoteQty": "0.000000",
                "status": "NEW",
                "timeInForce": "GTC",
                "type": "LIMIT_MAKER",
                "side": "BUY"
                }
            ]
            }
        """
        inst = cls()
        inst._url = Binance.BASE_ENDPOINT + Binance.API + '/order/oco'
        inst._method = 'POST'

        payload = 'symbol=' + market + '&side=' + side + \
            '&quantity=' + quantity + '&price=' + price + \
            '&stopPrice=' + stopPrice + '&stopLimitPrice=' + stopLimitPrice + \
            '&stopLimitTimeInForce=' + timeIF

        inst._payload = payload + '&timestamp=' + timestamp.create()
        inst._signature()

        return inst._submit()

    @classmethod
    def query(cls, listClientOrderId):
        """
        Retrieves a specific OCO

        Parameters
        ----------
            listClientOrderId (str): oco list client order id.

        Returns
        ----------
            (int, dict)
        
        >>> 200 api response
            {
                "orderListId": 27,
                "contingencyType": "OCO",
                "listStatusType": "EXEC_STARTED",
                "listOrderStatus": "EXECUTING",
                "listClientOrderId": "h2USkA5YQpaXHPIrkd96xE",
                "transactionTime": 1565245656253,
                "symbol": "LTCBTC",
                "orders": [
                    {
                    "symbol": "LTCBTC",
                    "orderId": 4,
                    "clientOrderId": "qD1gy3kc3Gx0rihm9Y3xwS"
                    },
                    {
                    "symbol": "LTCBTC",
                    "orderId": 5,
                    "clientOrderId": "ARzZ9I00CPM8i3NhmU9Ega"
                    }
                ]
            }
        """
        inst = cls()
        inst._url = Binance.BASE_ENDPOINT + Binance.API + '/orderList'
        inst._method = 'GET'
        inst._payload = 'origClientOrderId=' + listClientOrderId + '&timestamp=' + timestamp.create()
        inst._signature()

        return inst._submit()

    @classmethod
    def cancel(cls, market, listClientOrderId):
        """
        Cancel an entire Order List.

        Parameters
        ----------
            market (str): market name.
            listClientOrderId (str): oco list client order id.

        Returns
        ----------
            (int, dict)

        >>> 200 api response
            {
                "orderListId": 0,
                "contingencyType": "OCO",
                "listStatusType": "ALL_DONE",
                "listOrderStatus": "ALL_DONE",
                "listClientOrderId": "C3wyj4WVEktd7u9aVBRXcN",
                "transactionTime": 1574040868128,
                "symbol": "LTCBTC",
                "orders": [
                    {
                        "symbol": "LTCBTC",
                        "orderId": 2,
                        "clientOrderId": "pO9ufTiFGg3nw2fOdgeOXa"
                    },
                    {
                        "symbol": "LTCBTC",
                        "orderId": 3,
                        "clientOrderId": "TXOvglzXuaubXAaENpaRCB"
                    }
                ],
                "orderReports": [
                    {
                        "symbol": "LTCBTC",
                        "origClientOrderId": "pO9ufTiFGg3nw2fOdgeOXa",
                        "orderId": 2,
                        "orderListId": 0,
                        "clientOrderId": "unfWT8ig8i0uj6lPuYLez6",
                        "price": "1.00000000",
                        "origQty": "10.00000000",
                        "executedQty": "0.00000000",
                        "cummulativeQuoteQty": "0.00000000",
                        "status": "CANCELED",
                        "timeInForce": "GTC",
                        "type": "STOP_LOSS_LIMIT",
                        "side": "SELL",
                        "stopPrice": "1.00000000"
                    },
                    {
                        "symbol": "LTCBTC",
                        "origClientOrderId": "TXOvglzXuaubXAaENpaRCB",
                        "orderId": 3,
                        "orderListId": 0,
                        "clientOrderId": "unfWT8ig8i0uj6lPuYLez6",
                        "price": "3.00000000",
                        "origQty": "10.00000000",
                        "executedQty": "0.00000000",
                        "cummulativeQuoteQty": "0.00000000",
                        "status": "CANCELED",
                        "timeInForce": "GTC",
                        "type": "LIMIT_MAKER",
                        "side": "SELL"
                    }
                ]
            }
        """
        inst = cls()
        inst._url = Binance.BASE_ENDPOINT + Binance.API + '/orderList'
        inst.method = 'DELETE'
        inst._payload = 'symbol=' + market + '&listClientOrderId=' + listClientOrderId + '&timestamp=' + timestamp.create()
        inst._signature()

        return  inst._submit()
