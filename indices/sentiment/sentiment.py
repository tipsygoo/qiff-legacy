import pandas as pd

from time import sleep
from datetime import datetime as dt

from network import conntest

from common.notify import Notify
from common.logging import LogAgent

from indices.sentiment import analysis as sentiment
from indices.sentiment import index as sentiment_index
from indices.bootstrap import bootComponents, bootStreams

from config.system.datetime import ISO_STRING
from config.indices.sentiment import PRIME_MARKETS, SENTIMENT_INTERVAL


def bootstrap(App, Ind, Cmt):
    """
    Run sequence of commands to bootstrap indicator.

    Parameters
    ----------
        App (NamespaceProxy): application's control variables.
        Ind (NamespcaeProxy): index's control variables.
        Cmt (DictProxy): index components' data storage.

    Returns
    ----------
        (dict, multiprocessing Process)
    """
    LogAgent.append('EVENT', __file__, 'bootstrap', f'Bootstrapping {Ind.Name.lower()} index...', verbose=True)

    components = bootComponents(App, Ind, Cmt, PRIME_MARKETS, SENTIMENT_INTERVAL)
    ws_p = bootStreams(Ind, components, SENTIMENT_INTERVAL)

    return (components, ws_p)

def init(Ind, Cmt):
    """
    Initialize index's namespace and variables.

    Parameters
    ----------
        Ind (NamespaceProxy): index's control variables.
        Cmt (DictProxy): index components' data storage.

    Returns
    ----------
        (NamespaceProxy, DictProxy, pandas DataFrame)
    """
    Ind.Name = 'Sentiment'
    Ind.Ws_Active = False
    Ind.Ws_ConnErr = False

    for market in PRIME_MARKETS:
        Cmt[market] = pd.DataFrame(columns=['High Price', 'Low Price', 'Close Price', 'Quote Asset Volume'])

    return (Ind, Cmt)

def start(App, Ind, Cmt):
    """
    Bootstrap sentiment's componenents and monitor websocket connection while strategy is kept alive.

    Parameters
    ----------
        App (NamespaceProxy): applications's control variables.
        Ind (NamespaceProxy): index's control variables.
        Cmt (DictProxy): index components' data storage.
    """
    Ind, Cmt = init(Ind, Cmt)
    components, ws_p = bootstrap(App, Ind, Cmt)

    while not App.Strategy_Monitor:
        sleep(1)

    while App.Strategy_Monitor:
        retries = 0

        index = sentiment_index.create(Cmt)

        if not index.empty:
            App.Sentiment_Cycle, App.Sentiment_Trend = sentiment.sentiment(index)

        if Ind.Ws_ConnErr and not App.Ws_ConnErr:
            LogAgent.append('EVENT', __file__, 'start', 'Starting sentiment disconnection cycle...', verbose=True)

            startTime, faultyLayer = dt.now().strftime(ISO_STRING), 'WebSocket'

            while Ind.Ws_ConnErr and App.Strategy_Monitor:
                layer = conntest.sequence()

                if not layer:
                    Notify.notify(text=[
                        f'<b>{Ind.Name.upper()} DISCONNECTION</b>',
                        'Layer: ' + faultyLayer,
                        'Start: ' + startTime,
                        'End: ' + dt.now().strftime(ISO_STRING)
                    ])

                    ws_p = bootStreams(Ind, components)
                    Ind.Ws_Active = False
                    break

                else:
                    sleep(300 + 300 * retries)
                    faultyLayer = layer
                    retries += 1

        sleep(1)

    for market in components.keys():
        components[market].component_p.terminate()

    Ind.Ws_Active = False
    ws_p.terminate()
