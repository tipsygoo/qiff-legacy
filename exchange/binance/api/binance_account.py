from exchange.binance import timestamp
from exchange.binance.api.binance import Binance


class BinanceAccount(Binance):
    """
    User's account related requests.
    """
    @classmethod
    def account(cls):
        """
        Retrieve account information.

        Returns
        ----------
            (int, dict)

        >>> 200 api response
                {
                    'makerCommission': 10,
                    'takerCommission': 10,
                    'buyerCommission': 0,
                    'sellerCommission': 0,
                    'canTrade': True,
                    'canWithdraw': True,
                    'canDeposit': True,
                    'updateTime': 1659549628604,
                    'accountType': 'SPOT',
                    'balances': [{'asset': 'BTC', 'free': '0.02461011', 'locked': '0.00000000'},...]
                    'permissions': ['SPOT', 'LEVERAGED']
                }
        """
        inst = cls()
        inst._url = Binance.BASE_ENDPOINT + Binance.API + '/account'
        inst._method = 'GET'

        inst._payload = "timestamp=" + timestamp.create()
        inst._signature()

        return inst._submit()

    @classmethod
    def openorders(cls):
        """
        Retrieve user's open orders.

        Returns
        ----------
            (int, list)

        >>> 200 api response
            [
                {'symbol': 'SNTETH',
                'orderId': 107037355,
                'orderListId': -1,
                'clientOrderId': 'SNTETH20220715134253SELL_LIMIT',
                'price': '0.00002597',
                'origQty': '5234.00000000',
                'executedQty': '0.00000000',
                'cummulativeQuoteQty': '0.00000000',
                'status': 'NEW',
                'timeInForce': 'GTC',
                'type': 'LIMIT',
                'side': 'SELL',
                'stopPrice': '0.00000000',
                'icebergQty': '0.00000000',
                'time': 1657914173650,
                'updateTime': 1657914173650,
                'isWorking': True,
                'origQuoteOrderQty': '0.00000000'},
                ...
            ]
        """
        inst = cls()
        inst._url = Binance.BASE_ENDPOINT + Binance.API + '/openOrders'
        inst._method = 'GET'

        inst._payload = "timestamp=" + timestamp.create()
        inst._signature()

        return inst._submit()
