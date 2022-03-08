import pandas as pd
from datetime import datetime as dt

from filemanager import listDir

from config.datamining.collect import FRAME_DURATION, WINDOW_FRAMES_QTY
from config.datamining.directories import MINING_DATA_PATH, TICKERS_FOLDER


def getWindowFrames(reverse=False):
    frames = listDir(MINING_DATA_PATH + '/' + TICKERS_FOLDER)
    frames.sort()

    if not reverse:
        return frames[-WINDOW_FRAMES_QTY:]

    frames.reverse()
    return frames[:WINDOW_FRAMES_QTY]

def loadFrameTickers():
    tickersPath = MINING_DATA_PATH + '/' + TICKERS_FOLDER
    wFrames = getWindowFrames()
    frameTickers = {i:pd.read_csv(tickersPath + '/' + frame) for i, frame in enumerate(wFrames)}

    return frameTickers, (wFrames[0], wFrames[-1])

def isWindowComplete():
    wFrames = getWindowFrames(reverse = True)

    if len(wFrames) >= WINDOW_FRAMES_QTY:
        deltaTotal = 0

        for i, timeString in enumerate(wFrames):
            if i < len(wFrames) -1:
                delta = dt.strptime(timeString, '%Y%m%d %H%M%S') - dt.strptime(wFrames[i+1], '%Y%m%d %H%M%S')
                deltaTotal += delta.seconds

        windowSize = FRAME_DURATION * (WINDOW_FRAMES_QTY - 1)

        if round(deltaTotal/windowSize, 1) <= 1:
            print('Window complete')
            return True

    print('Pending window')
    return False
