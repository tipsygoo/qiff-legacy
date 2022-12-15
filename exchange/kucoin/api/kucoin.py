import os
from dotenv import load_dotenv

import json
import hmac, hashlib
import urllib3, certifi

from common.logging import LogAgent

from config.system.network import URL_CONNECT_TIMEOUT, URL_READ_TIMEOUT

load_dotenv()


class KuCoin(object):
    """Sign and send requests to kcoin Api."""
    HTTP = urllib3.PoolManager(cert_reqs='CERT_REQUIRED', ca_certs=certifi.where())
    TIMEOUT = urllib3.Timeout(connect=URL_CONNECT_TIMEOUT, read=URL_READ_TIMEOUT)

    BASE_ENDPOINT = os.getenv('KUCOIN_API_ENDPOINT')
    API = os.getenv('KUCOIN_API')

    def __init__(self):
        """
        Construct object instance.
        """
        self._url = ''
        self._method = ''
        self._payload = ''

        self.__header = {}
        self.__key = os.getenv('KUCOIN_PUBLIC_KEY')
        self.__secret = os.getenv('KUCOIN_SECRET_KEY')

    def __str__(self):
        """
        Custom string for an object.
        """
        pass

    def __repr__(self):
        """
        Printable representation of an object.
        """
        pass

    @property
    def url(self):
        return self._url

    @property
    def method(self):
        return self._method

    @property
    def payload(self):
        return self._payload

    def _submit(self):
        """
        Submit request to api.

        Returns
        ----------
            (int, object)
        """
        try:
            response = KuCoin.HTTP.request(self._method, self._url, headers=self.__header, timeout=KuCoin.TIMEOUT)
            data = json.loads(response.data.decode('utf-8'))

            if response.status != 200:
                LogAgent.append('API', __file__, 'KuCoin._submit', data['msg'])
                return (response.status, str(data['msg']))

            return (response.status, data)

        except Exception as e:
            LogAgent.append('NETWORK', __file__, 'KuCoin._submit', str(e))

            return (None, None)

    @classmethod
    def symbols(cls):
        """
        Get a list of available currency pairs for trading.

        Returns
        ----------
            (int, dict)

        >>> 200 response
            {
                "code": "200000",
                "data": [
                    {
                        "symbol": "GALAX-USDT",
                        "name": "GALA-USDT",
                        "baseCurrency": "GALAX",
                        "quoteCurrency": "USDT",
                        "feeCurrency": "USDT",
                        "market": "USDS",
                        "baseMinSize": "10",
                        "quoteMinSize": "0.001",
                        "baseMaxSize": "10000000000",
                        "quoteMaxSize": "99999999",
                        "baseIncrement": "0.0001",
                        "quoteIncrement": "0.00001",
                        "priceIncrement": "0.00001",
                        "priceLimitRate": "0.1",
                        "minFunds": "0.1",
                        "isMarginEnabled": true,
                        "enableTrading": true
                    },
                    ...
                ]
            }
        """
        inst = cls()
        inst._url = KuCoin.BASE_ENDPOINT + KuCoin.API + '/v2/symbols'
        inst._method = 'GET'

        return inst._submit()

    @classmethod
    def tickers24h(cls):
        """
        Retrieve all markets tickers for the last 24hr from server.

        Returns
        ----------
            (int, dict)

        >>> 200 response
            {
                "code": "200000",
                "data": {
                    "time":1602832092060,
                    "ticker":[
                        {
                            "symbol": "BTC-USDT",
                            "symbolName":"BTC-USDT",
                            "buy": "11328.9",
                            "sell": "11329",
                            "changeRate": "-0.0055",
                            "changePrice": "-63.6",
                            "high": "11610",
                            "low": "11200",
                            "vol": "2282.70993217",
                            "volValue": "25984946.157790431",
                            "last": "11328.9",
                            "averagePrice": "11360.66065903",
                            "takerFeeRate": "0.001",
                            "makerFeeRate": "0.001",
                            "takerCoefficient": "1",
                            "makerCoefficient": "1"
                        },
                        ...
                    ]
                }
            }
        """
        inst = cls()
        inst._url = KuCoin.BASE_ENDPOINT + KuCoin.API + '/v1/market/allTickers'
        inst._method = 'GET'

        return inst._submit()
