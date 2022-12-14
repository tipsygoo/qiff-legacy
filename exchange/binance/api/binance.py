import os
from dotenv import load_dotenv

import json
import hmac, hashlib
import urllib3, certifi

from common.logging import LogAgent

from config.system.network import URL_CONNECT_TIMEOUT, URL_READ_TIMEOUT

load_dotenv()


class Binance(object):
    """Sign and send requests to binance Api."""
    HTTP = urllib3.PoolManager(cert_reqs='CERT_REQUIRED', ca_certs=certifi.where())
    TIMEOUT = urllib3.Timeout(connect=URL_CONNECT_TIMEOUT, read=URL_READ_TIMEOUT)

    BASE_ENDPOINT = os.getenv('BINANCE_API_ENDPOINT')
    API = os.getenv('BINANCE_API')
    SAPI = os.getenv('BINANCE_SAPI')

    def __init__(self):
        """
        Construct object instance.
        """
        self._url = ''
        self._method = ''
        self._payload = ''

        self.__header = {}
        self.__key = os.getenv('BINANCE_PUBLIC_KEY')
        self.__secret = os.getenv('BINANCE_SECRET_KEY')

    def __str__(self):
        """
        Custom string for an object.
        """
        customStr = f"""
            Method: {self._method}
            Url: {self._url}
            Payload: {self._payload}
        """

        return customStr

    def __repr__(self):
        """
        Printable representation of an object.
        """
        return f'Binance("{self._method}", "{self._url}", "{self._payload}")'

    @property
    def url(self):
        return self._url

    @property
    def method(self):
        return self._method

    @property
    def payload(self):
        return self._payload

    def _signature(self):
        """
        Sing url for protected api enpoints.
        """
        signature = hmac.new(self.__secret.encode('utf-8'), self._payload.encode('utf-8'), hashlib.sha256).hexdigest()

        self._url = self._url + '?' + self._payload + '&signature=' + signature
        self.__header = {'X-MBX-APIKEY' : self.__key}

    def _submit(self):
        """
        Submit request to api.

        Returns
        ----------
            (int, object)

        >>> 429 | 418 response (IP limits)
            response.headers.decode('utf-8')['x-mbx-used-weight' | 'x-mbx-used-weight-1m']
        """
        try:
            response = Binance.HTTP.request(self._method, self._url, headers=self.__header, timeout=Binance.TIMEOUT)
            data = json.loads(response.data.decode('utf-8'))

            if response.status != 200:
                LogAgent.append('API', __file__, 'Binance._submit', data['msg'])
                return (response.status, str(data['msg']))

            return (response.status, data)

        except Exception as e:
            LogAgent.append('NETWORK', __file__, 'Binance._submit', str(e))

            return (None, None)

    @classmethod
    def exchange(cls):
        """
        Get request to retrieve exchange's information.

        Returns
        ----------
            (int, dict)

        >>> 200 response
                {
                    "timezone": "UTC",
                    "serverTime": 1565246363776,
                    "rateLimits": [
                        { 
                          //Defined in the `ENUM definitions` section under `Rate Limiters (rateLimitType)`.
                          //All limits are optional
                        }
                    ],
                    "exchangeFilters": [
                        //Defined in the `Filters` section.
                        //All filters are optional.
                     ],
                    "symbols": [
                        {
                            "symbol": "ETHBTC",
                            "status": "TRADING",
                            "baseAsset": "ETH",
                            "baseAssetPrecision": 8,
                            "quoteAsset": "BTC",
                            "quotePrecision": 8,
                            "quoteAssetPrecision": 8,
                            "orderTypes": [
                                "LIMIT",
                                "LIMIT_MAKER",
                                "MARKET",
                                "STOP_LOSS",
                                "STOP_LOSS_LIMIT",
                                "TAKE_PROFIT",
                                "TAKE_PROFIT_LIMIT"
                            ],
                            "icebergAllowed": true,
                            "ocoAllowed": true,
                            "quoteOrderQtyMarketAllowed": true,
                            "allowTrailingStop": false,
                            "cancelReplaceAllowed": false,
                            "isSpotTradingAllowed": true,
                            "isMarginTradingAllowed": true,
                            "filters": [ 
                                //These are defined in the Filters section.
                                //All filters are optional
                            ],
                            "permissions": [
                                "SPOT",
                                "MARGIN"
                            ]
                        }
                    ]
                }
        """
        inst = cls()
        inst._url = Binance.BASE_ENDPOINT + Binance.API + '/exchangeInfo'
        inst._method = 'GET'

        return inst._submit()

    @classmethod
    def orderbook(cls, market, limit=False):
        """
        Get market's orderbook (depth).

        Parameters
        ----------
            market (str): market name
            limit (int): amount of orders to retrieve

        Returns
        ----------
            (int, dict)

        >>> 200 response
                {
                    "lastUpdateId": 1027024,
                    "bids": [
                        [
                        "4.00000000",     // PRICE
                        "431.00000000"    // QTY
                        ]
                    ],
                    "asks": [
                        [
                        "4.00000200",
                        "12.00000000"
                        ]
                    ]
                }
        """
        inst = cls()
        url = Binance.BASE_ENDPOINT + Binance.API + '/depth?symbol=' + market
        inst._url = url if not limit else url + '&limit=' + str(limit)
        inst._method = 'GET'

        return inst._submit()
  
    @classmethod
    def marketprice(cls, market):
        """
        Retrieve market price information from server.

        Parameters
        ----------
            market (str): market name

        Returns
        ----------
            (int, dict)

        >>> 200 response
            {
                'symbol': 'BTCUSDT',
                'price': '23331.31000000'
            }
        """
        inst = cls()
        inst._url = Binance.BASE_ENDPOINT + Binance.API + '/ticker/price?symbol=' + market
        inst._method = 'GET'

        return inst._submit()

    @classmethod
    def tickers24h(cls):
        """
        Retrieve all markets tickers for the last 24hr from server.

        Returns
        ----------
            (int, list)

        >>> 200 response
            [
                {'symbol': 'ETHBTC',
                'priceChange': '-0.00129800',
                'priceChangePercent': '-1.810',
                'weightedAvgPrice': '0.07090573',
                'prevClosePrice': '0.07171600',
                'lastPrice': '0.07041800',
                'lastQty': '0.03690000',
                'bidPrice': '0.07041800',
                'bidQty': '8.96250000',
                'askPrice': '0.07041900',
                'askQty': '5.03400000',
                'openPrice': '0.07171600',
                'highPrice': '0.07179600',
                'lowPrice': '0.07000100',
                'volume': '103664.94530000',
                'quoteVolume': '7350.43861149',
                'openTime': 1659473506245,
                'closeTime': 1659559906245,
                'firstId': 361086139,
                'lastId': 361417424,
                'count': 331286},
                ...
            ]
        """
        inst = cls()
        inst._url = Binance.BASE_ENDPOINT + Binance.API + '/ticker/24hr'
        inst._method = 'GET'

        return inst._submit()

    @classmethod
    def marketKlines(cls, market, interval, limit=False):
        """
        Retrieve market's klines from server.

        Parameters
        ----------
            market (str): market name
            interval (str): interval string ('3m', '1H', '1W')
            limit (int): Amount of registers to retrieve

        Returns
        ----------
            (int, list)

        >>> 200 response
            [
                [1659470220000,         // Open time
                '23012.22000000',       // Open Price
                '23014.20000000',       // High Price
                '22935.04000000',       // Low Price
                '22951.21000000',       // Close Price
                '522.50793000',         // Volume
                1659470399999,          // Close time
                '12004478.95180970',    // Quote asset volume
                10782,                  // Number of trades
                '199.26372000',         // Taker buy base asset volume
                '4577559.35351370',     // Taker buy quote asset volume
                '0'],                   // Ignore.
                ...
            ]
        """
        inst = cls()
        url = Binance.BASE_ENDPOINT + Binance.API + '/klines?symbol=' + market + '&interval=' + interval
        inst._url = url if not limit else url + '&limit=' + str(limit)
        inst._method = 'GET'

        return inst._submit()
