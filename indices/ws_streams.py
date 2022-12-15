import json

from common.logging import LogAgent
from exchange.binance.api.wss import BinanceWss


def streams(Ind, components, interval):
    """
    Create a websocket connection and keep receiving index-component string-data from the server.

    Parameters
    ----------
        Ind (NamespaceProxy): index's control variables.
        components (dict): index component objects for each market.
        interval (str): interval for streaming klines.
    """
    markets = list(components.keys())

    bwss = BinanceWss(markets, interval)
    bwss.klinestream() ; ws = bwss.connection()
    Ind.Ws_Active = True

    while Ind.Ws_Active:
        try:
            socketData = ws.recv()
            data = json.loads(socketData)['data'] if len(markets) > 1 else json.loads(socketData)
            components[data['s']].wsStreamsQ.put(data)
        except Exception as e:
            Ind.Ws_Active = False ; Ind.Ws_ConnErr = True
            LogAgent.append('WS', __file__, 'streams', str(e))

    ws.close()
    LogAgent.append('INFO', __file__, 'streams', f'{Ind.Name} WebSocket closed')
