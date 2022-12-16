import json

from common.logging import LogAgent
from exchange.binance.api.wss import BinanceWss

from config.strategy.cft.trade import TRADE_INTERVAL


def sniffStreams(App, sniffers):
    """
    Create a websocket connection and keep receiving sniff string-data from the server.

    Parameters
    ----------
        App (NamespaceProxy): application's control variables
        sniffers (dict): sniff objects correspoding to each market
    """
    markets = list(sniffers.keys())

    bwss = BinanceWss(markets, TRADE_INTERVAL)
    bwss.klinestream() ; ws = bwss.connection()
    App.Ws_Active = True

    while App.Ws_Active:
        try:
            socketData = ws.recv()
            data = json.loads(socketData)['data'] if len(markets) > 1 else json.loads(socketData)
            sniffers[data['s']].wsStreamsQ.put(data)
        except Exception as e:
            App.Ws_Active = False ; App.Ws_ConnErr = True
            LogAgent.append('WS', __file__, 'sniffStreams', str(e))

    ws.close()
    LogAgent.append('INFO', __file__, 'sniffStreams', 'WebSocket closed')

    App.Strategy_Restart = True if not App.Ws_ConnErr else False
