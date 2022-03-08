#!/usr/bin/env python3

import sys
from os.path import dirname, realpath
current = dirname(realpath(__file__))
parent = dirname(dirname(current))
sys.path.append(parent)

import multiprocessing as mp
from multiprocessing import Process, Manager

from time import sleep
from datetime import datetime as dt

from common.formatting import Text

from exchangeinfo import Exchange
from pretreat.dataframes import processTickers24h

from datamining.collect.utils import windows, tickers, klines
from datamining.collect.utils.cmdopts import parseOptions
from datamining.collect.utils.filesystem import createWindowDirStructure

from config.datamining.assets import QUOTE_ASSETS
from config.datamining.collect import FRAME_DURATION


def bootstrap():
    currentTime = dt.now()
    frames = windows.getWindowFrames()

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
    frameTime = nsMain.initTime

    while nsMain.alive:
        elapsedTime = dt.now() - frameTime

        if elapsedTime.seconds >= FRAME_DURATION:
            frameTime = dt.now()
            tickers.dumpTickers24h(frameTime)

            if windows.isWindowComplete():
                frameTickers, wIdx = windows.loadFrameTickers()
                frameTickers = {key:processTickers24h(frameTickers[key], Exchange.Symbols(), QUOTE_ASSETS) for key in frameTickers.keys()}
                print('Tickers loaded...')

                mkts = tickers.analyzeTickers24h(frameTickers)
                windowDir = createWindowDirStructure(mkts, wIdx[0], wIdx[1])

                if not windowDir:
                    print('Directory structure not created correctly ', wIdx[0], wIdx[1])

                else:
                    print('Dumping klines...')
                    klines.dumpKlines(mkts, windowDir)

        explorationDelta = FRAME_DURATION - elapsedTime.seconds
        sleepTime = explorationDelta if explorationDelta > 0 else FRAME_DURATION
        nsMain.alive and sleep(sleepTime)

def trackDuration(nsMain, duration):
    while nsMain.alive:
        elapsedTime = dt.now() - nsMain.initTime

        if elapsedTime.seconds / 3600 > duration:
            nsMain.alive = False
        sleep(60)

def main(hours):
    nsMain = Manager().Namespace()

    nsMain.alive = True
    nsMain.initTime = bootstrap()

    frameControl_p = Process(name = 'p[frameControl]', target = frameControl, args = [nsMain])
    frameControl_p.start()
    print(Text.PURPLE + 'Frame control started, PID => {}'.format(frameControl_p.pid) + Text.END)

    trackDuration(nsMain, hours)
    frameControl_p.join()

    print(Text.PURPLE + 'Tickers24h and  Klines collection completed!' + Text.END)


if __name__ == "__main__":
    mp.set_start_method('fork')

    opts = parseOptions(sys.argv[1:])
    main(opts['hours'])
