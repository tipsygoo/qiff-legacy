import pandas as pd
from datetime import datetime as dt

from config.cft.assets import PERMITTED_CLOSE_TIME_DELTA
from config.exchange.binance import BINANCE_SERVER_MS_FACTOR


def safeDivision(x, y):
    """
    Avoid division by cero error.

    Args:
        x (float): numerator
        y (float): denominator

    Returns:
        float
    """
    return x/y if y else 0.0

def truncate(n , decimals):
    """
    Remove decimals from number n.

    Args:
        n (float): number to remove decimals from
        decimals (int): amount of decimals to keep

    Returns:
        float | int
    """
    multiplier = 10 ** decimals
    number = int(n * multiplier) / multiplier

    return number if decimals > 0 else int(number)

def tradable(market, exchange):
    """
    Detect if market is tradable in exchange.

    Args:
        market (str): name of the market
        exchange (dict): exchange information

    Returns:
        bool
    """
    try:
        return True if exchange[market]['status'] == 'TRADING' else False
    except:
        return False

def lvgt(market):
    """
    Find if market is special laveraged token. True if market contains the strings 'UPUSDT' or 'DOWNUSDT'.

    Args:
        market (str): name of the market

    Returns:
        bool
    """
    return  market.find('UPUSDT') != -1 or market.find('DOWNUSDT') != -1

def extractQuoteAsset(market, assets):
    """
    Extract "quote" asset from market name.

    Args:
        market (str): name of the market
        assets (list): quote assets currently available for trading

    Return:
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

    Args:
        market (str): name of the market
        assets (list): quote assets currently available for trading

    Return:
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

    Args:
        files (list): List of filenames

    Returns:
        list
    """
    files = list(pd.Series(files, dtype='string').transform(lambda x: x.split('.')[0]).values)

    return files

def closetimeOutOfRange(timestamp):
    """
    Verify if ticker closetime has a significant lag (it is out of range).

    Args:
        timestamp (int): binance server timestamp

    Returns:
        bool
    """
    delta = dt.now() - dt.fromtimestamp(timestamp / BINANCE_SERVER_MS_FACTOR)

    return False if delta.days == 0 and delta.seconds <= PERMITTED_CLOSE_TIME_DELTA else True
