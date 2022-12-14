import ssl
import websocket

import os
from dotenv import load_dotenv

load_dotenv()


class BinanceWss(object):
    """
    Construct a stream-string and create a connection to websocket server.
    """
    WSS = os.getenv('BINANCE_WSS_ENDPOINT')

    def __init__(self, markets, interval):
        """
        Initialize class attributes.

        Parameters
        ----------
            markets (list): markets to include in string.
            interval (str): klines interval to stream.
        """
        self.markets = markets
        self.interval = interval
        self._stream = ''

    def __str__(self):
        """
        Custom string for an object.
        """
        customStr = f"""
            Markets: {self.markets}
            Interval: {self.interval}
        """
        return customStr

    def __repr__(self):
        """
        Printable representation of an object.
        """
        return f'BinanceWss("{self.markets}", "{self.interval}")'

    @property
    def stream(self):
        return self._stream

    def klinestream(self):
        """
        Create string to stream markets' real-time klines data.
        """
        for n, market in enumerate(self.markets):
            if n < len(self.markets) - 1:
                self._stream = self._stream + market.lower() + '@kline_' + self.interval + '/'
            else:
                self._stream = self._stream + market.lower() + '@kline_' + self.interval

    def connection(self):
        """
        Create a websocket connection.

        Returns
        ----------
            WebSocket

        >>> wss payload
            {
                "e": "kline",       // Event type
                "E": 123456789,     // Event time
                "s": "BNBBTC",      // Symbol
                "k": {
                    "t": 123400000, // Kline start time
                    "T": 123460000, // Kline close time
                    "s": "BNBBTC",  // Symbol
                    "i": "1m",      // Interval
                    "f": 100,       // First trade ID
                    "L": 200,       // Last trade ID
                    "o": "0.0010",  // Open price
                    "c": "0.0020",  // Close price
                    "h": "0.0025",  // High price
                    "l": "0.0015",  // Low price
                    "v": "1000",    // Base asset volume
                    "n": 100,       // Number of trades
                    "x": false,     // Is this kline closed?
                    "q": "1.0000",  // Quote asset volume
                    "V": "500",     // Taker buy base asset volume
                    "Q": "0.500",   // Taker buy quote asset volume
                    "B": "123456"   // Ignore
                }
            }
        """
        url = BinanceWss.WSS + '/stream?streams=' + self.stream if len(self.markets) > 1 else BinanceWss.WSS + '/ws/' + self.stream
        ws = websocket.create_connection(url, sslopt={'cert_reqs':ssl.CERT_NONE})

        return ws
