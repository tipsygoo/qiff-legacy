import numpy as np


def histAnalysis(hist):
    """
    Analyze the hist value and returns a string with the corresponding sign.

    Parameters
    ----------
        hist (float): macd hist value

    Returns
    ----------
        str
    """
    return '+' if hist > 0 else '-'

def cycleAnalysis(ema, price):
    """
    Analyzes if cycle is positive or negative by comparing ema indicator with 
    weighted normalized Close Price.

    Parameters
    ----------
        ema (float): current ema value.
        price (float): current close price.

    Returns
    ----------
        str
    """
    return '+' if ema < price else '-'

def trendAnalysis(a):
    """
    Analyze index cycle by checking the sign of the last (n) macd hist deltas.

    Parameters
    ----------
        a (numpy array): array containing the deltas between the last n macd hist values.

    Returns
    ----------
        str
    """
    if all(a > 0):
        return 'up'
    if all(a < 0):
        return 'down'
    if (a[-1] < 0) and (a[-2] > 0):
        return 'top'
    if (a[-1] > 0) and (a[-2] < 0):
        return 'bottom'

    return 'up' if a[-1] > 0 else 'down'

def sentiment(index):
    """
    Get market sentiment by extracting current cycle and trend.

    Parameters
    ----------
        index (pandas DataFrame):

    Returns
    ----------
        (str, str): (cycle, trend)
    """
    cycle = cycleAnalysis(index['EMA'].iloc[-1], index['nwCPRICE'].iloc[-1])
    trend = trendAnalysis(np.diff(index['MACD HIST'][-5:]))

    return (cycle, trend)
