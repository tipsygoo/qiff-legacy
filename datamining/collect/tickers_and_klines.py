#!/usr/bin/env python3

import sys
from os.path import dirname, realpath, basename
current = dirname(realpath(__file__))
parent = dirname(dirname(current))
sys.path.append(parent)

import multiprocessing as mp
from multiprocessing import Process, Manager

from time import sleep
from datetime import datetime as dt

from common.formatting import Text

from datamining.collect.utils import window, tickers, klines
from datamining.collect.utils.cliopts import parseOptions
from datamining.collect.utils.fs import createWindowDirStructure

from config.datamining.collect import FRAME_DURATION, WINDOW_FRAMES_QTY


def bootstrap():
    """
    Get initial current tickers time.
    If delta time with last stored tickers is longer than FRAME_DURATION dump new tickers.

    Returns
    ----------
        datetime
    """
    currentTime = dt.now()
    frames = window.windowedTickers()

    if frames:
        lastFrameTime = frames[-1]
        lastTime = dt.strptime(lastFrameTime, '%Y%m%d %H%M%S')
        delta = currentTime - lastTime

        if delta.seconds <= FRAME_DURATION:
          return lastTime

    if not tickers.dumpTickers24h(currentTime):
        sys.exit('Initial tickers not retrieved from API')

    return currentTime

def frameControl(nsMain):
    """
    Identify if a window is complete then analyze tickers

    Parameters
    ----------
        nsMain (NamespaceProxy): Control variables
    """
    frameTime = nsMain.initTime

    while nsMain.alive:
        elapsedTime = dt.now() - frameTime

        if elapsedTime.seconds >= FRAME_DURATION:
            frameTime = dt.now()
            tickers.dumpTickers24h(frameTime)

            if window.isSpacedWindowComplete():
                wTickers, wIdxs = window.windowedTickersDfs()
                wTickers = {key:tickers.processTickers24hDf(wTickers[key]) for key in wTickers.keys()}
                wTickers = tickers.keepCommonSymbols(wTickers)
                print('Tickers loaded...')

                mkts = tickers.analyzeTickers24h(wTickers)
                windowDir = createWindowDirStructure(mkts, wIdxs['init'], wIdxs['end'])

                if not windowDir:
                    print('Directory structure not created correctly ', wIdxs['init'], wIdxs['end'])
                else:
                    print('Dumping klines...')
                    klines.dumpKlines(windowDir, mkts)

        explorationDelta = FRAME_DURATION - elapsedTime.seconds
        sleepTime = explorationDelta if explorationDelta > 0 else FRAME_DURATION
        nsMain.alive and sleep(sleepTime)

def trackDuration(nsMain, duration):
    """
    Subprocess to track execution duration of the script

    Parameters
    ----------
        nsMain (NamespaceProxy): Control variables
        duration (int): total duration in seconds to run the script
    """
    while nsMain.alive:
        elapsedTime = dt.now() - nsMain.initTime

        if elapsedTime.seconds > duration:
            nsMain.alive = False
        sleep(60)

def main(opts):
    """
    Initialize and manage subprocess

    Parameters
    ----------
        opts (dict): cli user options
    """
    nsMain = Manager().Namespace()
    nsMain.alive = True
    nsMain.initTime = bootstrap()

    print(Text.PURPLE + 'WINDOW HAS {} FRAMES OF {}s EACH'.format(WINDOW_FRAMES_QTY, FRAME_DURATION))

    frameControl_p = Process(name = 'p[frameControl]', target = frameControl, args = [nsMain])
    frameControl_p.start()
    print(Text.PURPLE + 'Frame control started, PID => {}'.format(frameControl_p.pid) + Text.END)

    trackDuration(nsMain, opts['sec'])
    frameControl_p.join()

    print(Text.PURPLE + 'Tickers24h and  Klines collection completed!' + Text.END)

if __name__ == "__main__":
    mp.set_start_method('fork')

    opts = parseOptions(sys.argv[1:], basename(__file__))

    main(opts)
