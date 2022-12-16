import pandas as pd
from datetime import datetime as dt

from config.exchange.binance import BINANCE_SERVER_MS_FACTOR
from config.strategy.cft.assets import PERMITTED_CLOSETIME_LAG


def safeDivision(x, y):
    """
    Avoid division by cero error.

    Parameters
    ----------
        x (float): numerator
        y (float): denominator

    Returns
    ----------
        float
    """
    return x/y if y else 0.0

def truncate(n , decimals):
    """
    Remove decimals from number n.

    Parameters
    ----------
        n (float): number to remove decimals from
        decimals (int): amount of decimals to keep

    Returns
    ----------
        float | int
    """
    multiplier = 10 ** decimals
    number = int(n * multiplier) / multiplier

    return number if decimals > 0 else int(number)

def tradable(market, exchange):
    """
    Detect if market is tradable in exchange.

    Parameters
    ----------
        market (str): name of the market
        exchange (dict): exchange information

    Returns
    ----------
        bool
    """
    try:
        return True if exchange[market]['status'] == 'TRADING' else False
    except:
        return False

def lvgt(market):
    """
    Find if market is a special laveraged token.
    True when market contains the strings 'UPUSDT' or 'DOWNUSDT'.

    Parameters
    ----------
        market (str): name of the market

    Returns
    ----------
        bool
    """
    return  market.find('UPUSDT') != -1 or market.find('DOWNUSDT') != -1

def extractQuoteAsset(market, assets):
    """
    Extract "quote" asset from market name.

    Parameters
    ----------
        market (str): name of the market
        assets (list): quote assets currently available for trading

    Returns
    ----------
        str
    """
    for asset in assets:
        idx = len(asset)
        if market[-idx:] == asset: 
            return asset

    return False

def extractBaseAsset(market, assets):
    """
    Extract "base" asset from market name.

    Parameters
    ----------
        market (str): name of the market
        assets (list): quote assets currently available for trading

    Returns
    ----------
        str
    """
    for asset in assets:
        idx = len(asset)
        if market[-idx:] == asset:
            return market[:-idx]

    return False

def removeExtensions(files):
    """
    Removes the extension from a list of filenames.

    Parameters
    ----------
        files (list): List of filenames

    Returns
    ----------
        list
    """
    files = list(pd.Series(files, dtype='string').transform(lambda x: x.split('.')[0]).values)

    return files

def isCloseTimeLagging(timestamp):
    """
    Verify if ticker's closetime has a significant lag (it is out of range).

    Parameters
    ----------
        timestamp (int): binance server timestamp

    Returns
    ----------
        bool
    """
    delta = dt.now() - dt.fromtimestamp(timestamp / BINANCE_SERVER_MS_FACTOR)

    return False if delta.days == 0 and delta.seconds <= PERMITTED_CLOSETIME_LAG else True

def minmaxScaling(x, Xmin, Xmax):
    """
    Scale an array of values using a fixed min/max as reference.
    Useful to normalize price features.

    Parameters
    ----------
        x (numpy.ndarray): list of values to normalized
        Xmin (float): minimum value
        Xmax (float): maximum value

    Returns
    ----------
        numpy.ndarray
    """
    nX = (x - Xmin) / (Xmax - Xmin)

    return nX
