from time import sleep
from datetime import datetime as dt

from common.notify import Notify
from common.logging import LogAgent

from network import conntest
from dataframe import dataframe

from strategy.cft.assets import top_markets
from controllers.assets import api_top_markets

from strategy.bootstrap import bootSniffers, bootWssSniffStreams

from config.system.datetime import ISO_STRING
from config.system.network import CONN_ATTEMPTS
from config.strategy.engine import EXPLORATION_WAIT_TIME, RESET_ON_EXPLORATION


def exploration(App):
    """
    Search for markets when time threashold is reached.
    Restarts strategy when new markets are found.

    Parameters
    ----------
        App (NamespaceProxy): Application's control variables
    """
    while App.Explore_Markets:
        App.Tops_UpdateTime = api_top_markets.getUpdatedTime()
        delta = dt.now() - dt.strptime(App.Tops_UpdateTime, ISO_STRING)

        if (delta.seconds >= EXPLORATION_WAIT_TIME or delta.days >= 1) and not App.Ws_ConnErr:
            df = dataframe.tickers24h()

            ## Divergence Trading Sub Process Here ?

            App.Top_Markets = top_markets.explore(df)
            mrestart = top_markets.marketsRestart(App.Top_Markets, App.Running_Sniffers)

            if RESET_ON_EXPLORATION or mrestart:
                if App.Ws_Active:
                    App.Ws_Active = False
                elif App.Strategy_Monitor:
                    App.Strategy_Restart = True

        elif False:
            ## Divergence Trading Sub Process Here
            pass

        if not App.Strategy_Monitor:
            App.Startup_Exploring = False

        explorationDelta = EXPLORATION_WAIT_TIME - delta.seconds
        sleepTime = explorationDelta if explorationDelta > 0 else EXPLORATION_WAIT_TIME

        sleep(sleepTime)

def bootstrap(App):
    """
    Run sequence of commands to bootstrap strategy.

    Parameters
    ----------
        App (NamespaceProxy): application's control variables.

    Returns
    ----------
        (dict, multiprocessing Process)
    """
    LogAgent.append('EVENT', __file__, 'bootstrap', 'Bootstrapping...', verbose=True)

    App.Running_Sniffers = []

    sniffers = bootSniffers(App)
    ws_p = bootWssSniffStreams(App, sniffers)

    return (sniffers, ws_p)

def start(App):
    """
    Bootstrap sniffers and monitor websocket connection while strategy is kept alive.

    Parameters
    ----------
        App (NamespaceProxy): application's control variables.
    """
    App.Top_Markets = api_top_markets.markets()

    # Avoid a quick restart when exploration happens at startup.
    while App.Startup_Exploring:
        sleep(1)

    sniffers, ws_p = bootstrap(App)
    App.Strategy_Monitor = True

    while App.Strategy_Monitor:
        retries = 0

        for market in sniffers.keys():
            sniff = sniffers[market]

            if sniff.sniffer_p.is_alive() and sniff.market not in App.Running_Sniffers:
                App.Running_Sniffers += [sniff.market]

        # New market found or exploration restart, terminate ws and restart strategy.
        if App.Strategy_Restart and not App.Ws_ConnErr:
            LogAgent.append('EVENT', __file__, 'start', 'Restarting strategy...', verbose=True)

            App.Ws_Active = False

            for market in sniffers.keys():
                sniffers[market].sniffer_p.is_alive()
                sniffers[market].sniffer_p.join()

            if ws_p.is_alive():
                ws_p.terminate()
                ws_p.join()
                LogAgent.append('INFO', __file__, 'start', 'WebSocket subprocess terminated...', verbose=True)

            sniffers, ws_p = bootstrap(App)
            App.Strategy_Restart = False

        if App.Ws_ConnErr:
            LogAgent.append('EVENT', __file__, 'start', 'Starting disconnection cycle...', verbose=True)

            startTime, faultyLayer = dt.now().strftime(ISO_STRING), 'WebSocket'

            while retries <= CONN_ATTEMPTS:
                LogAgent.append('INFO', __file__, 'start', f'Re-connection attempt #{retries + 1}', verbose=True)

                layer = conntest.sequence()

                if not layer:
                    Notify.notify(text=[
                        '<b>DISCONNECTION CYCLE</b>',
                        'Layer: ' + faultyLayer,
                        'Start: ' + startTime,
                        'End: ' + dt.now().strftime(ISO_STRING)
                    ])

                    ws_p = bootWssSniffStreams(App, sniffers)
                    App.Ws_ConnErr = False
                    break

                elif retries == CONN_ATTEMPTS:
                    App.Ws_ConnErr = False
                    App.Strategy_Monitor = False
                    break

                else:
                    sleep(300 + 300 * retries)
                    faultyLayer = layer
                    retries += 1

        sleep(1)

    for market in sniffers.keys():
        sniffers[market].sniffer_p.terminate()

    App.Ws_Active = False
    ws_p.terminate()

    App.Explore_Markets = False

    # Notify.notify(text=['Engine terminated...'])
