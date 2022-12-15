#!/usr/bin/env python3

import sys
from os.path import basename

import multiprocessing as mp
from multiprocessing import Process, Manager

from account.wallet import Wallet
from common.logging import LogAgent

from utilities.app.cliopts import parseOptions
from utilities.assets import tempdata_cleanup

from indices.sentiment import sentiment
from indices.lookahead import lookahead

from strategy import engine
from strategy import validate


def init(opts):
    """
    Initialize application's namespace and control variables.

    Parameters
    ----------
        opts (dict): cli application's options.

    Returns
    ----------
        (NamespaceProxy, DictProxy)
    """
    App = Manager().Namespace()

    App.Explore_Markets = True
    App.Startup_Exploring = True

    App.Strategy_Monitor = False
    App.Strategy_Restart = False

    App.Ws_Active = False
    App.Ws_ConnErr = False

    App.Top_Markets = []
    App.Running_Sniffers = []
    App.Sweep_Frames = -1
    App.Tops_UpdateTime = -1

    App.Mocked_Trading = opts['mock']

    App.Sentiment_Ws_Active = False
    App.Sentiment_Ws_ConnErr = False
    App.Lookahead_Ws_Active = False
    App.Lookahead_Ws_ConnErr = False

    App.Sentiment_Cycle = None
    App.Sentiment_Trend = None

    App.LookAhead_Cycle = None
    App.LookAhead_Trend = None
    App.LookAhead_Disruption = False

    App.Wlt = Wallet(offline=opts['mock'])

    return (App)

def main(App):
    """
    Initialize qiff app control variables and subprocesses.

    Parameters
    ----------
        App (NamespaceProxy): application's global control variables.
        Smt (DictProxy): dictionary to story each index component's market data.
    """
    validate.cftglobals()
    tempdata_cleanup.cleanup()

    # SentimentInd = Manager().Namespace()
    # SentimentCmt = Manager().dict()
    # sentiment_p = Process(name='p[sentiment.start]', target=sentiment.start, args=[App, SentimentInd, SentimentCmt])
    # sentiment_p.start()

    # LookAheadInd = Manager().Namespace()
    # LookAheadCmt = Manager().dict()
    # lookahead_p = Process(name='p[lookahead.start]', target=lookahead.start, args=[App, LookAheadInd, LookAheadCmt])
    # lookahead_p.start()

    exploration_p = Process(name='p[engine.exploration]', target=engine.exploration, args=[App])
    exploration_p.start()
    LogAgent.append('EVENT', __file__, 'main', f'Exploration subprocess started {exploration_p.name} PID {exploration_p.pid}', verbose=True)

    LogAgent.append('EVENT', __file__, 'main', f'Starting engine...', verbose=True)
    engine.start(App)

    exploration_p.join()

    LogAgent.append('INFO', __file__, 'main', 'Application ended', verbose=True)

if __name__ == "__main__":
    mp.set_start_method('fork')

    opts = parseOptions(sys.argv[1:], basename(__file__))
    App = init(opts)

    main(App)
