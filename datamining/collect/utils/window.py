from datetime import datetime as dt

from config.datamining.collect import FRAME_DURATION, WINDOW_FRAMES_QTY

from datamining.collect.utils.tickers import listTickers24h, loadTickers24h


def allTickers(reverse=False):
    """
    List all stored tickers

    Parameters
    ----------
        reverse (bool): Flag to return a inverted list

    Returns
    ----------
        list
    """
    tickers = listTickers24h()

    if reverse:
        tickers.reverse()

    return tickers

def windowedTickers(reverse=False):
    """
    List only the tickers belonging to a window

    Parameters
    ----------
        reverse (bool): Flag to return a inverted windowed list of tickers

    Returns
    ----------
        list
    """
    tickers = listTickers24h()

    if not reverse:
        return tickers[-WINDOW_FRAMES_QTY:]

    tickers.reverse()
    return tickers[:WINDOW_FRAMES_QTY]

def windowedTickersDfs():
    """
    Load tickers24h dataframe for each frame of the window.

    Returns
    ----------
        dict, dict: All 24h tickers, Tickers' name for init and end frames
    """
    wTickers = windowedTickers()
    tickersDfs = loadTickers24h(wTickers)

    return tickersDfs, {'init': wTickers[0], 'end': wTickers[-1]}

def isFittedWindowComplete():
    """
    Verification if a fitted window is complete.
    Fitted window: next window is calculated at each frame increment, tickers are intercaleted

    Returns
    ----------
        bool
    """
    wTickers = windowedTickers(reverse = True)

    if len(wTickers) >= WINDOW_FRAMES_QTY:
        deltaTotal = 0

        for i, timeString in enumerate(wTickers):
            if i < len(wTickers) -1:
                delta = dt.strptime(timeString, '%Y%m%d %H%M%S') - dt.strptime(wTickers[i+1], '%Y%m%d %H%M%S')
                deltaTotal += delta.seconds

        windowSize = FRAME_DURATION * (WINDOW_FRAMES_QTY - 1)

        if round(deltaTotal/windowSize, 1) <= 1:
            print('Window complete')
            return True

    print('Pending window')
    return False

def isSpacedWindowComplete():
    """
    Verification if a spaced window is complete.
    Spaced window: next window starts after the last frame of previous window.

    Returns
    ----------
        bool
    """
    tickers = allTickers(reverse = True)

    lastFrameIdx = len(tickers) - 1
    for i, timeString in enumerate(tickers):
        if i < len(tickers) - 1:
            delta = dt.strptime(timeString, '%Y%m%d %H%M%S') - dt.strptime(tickers[i+1], '%Y%m%d %H%M%S')

            if round(delta.seconds/FRAME_DURATION, 1) > 1:
                lastFrameIdx = i
                break

    lastConsecutiveFrames = tickers[:lastFrameIdx+1]
    maxFrameIdx = len(lastConsecutiveFrames) - 1
    qtyFactor = WINDOW_FRAMES_QTY - 1

    if not maxFrameIdx or maxFrameIdx % qtyFactor != 0:
        print('Pending window')
        return False

    print('Window complete')
    return True
