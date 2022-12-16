import pandas as pd

from filesystem.interface import listDir
from config.datamining.directories import MINING_DATA_PATH, KLINES_FOLDER

klinesPath = MINING_DATA_PATH + '/' + KLINES_FOLDER


def listAll():
    """
    List all stored windows

    Returns
    ----------
        list: containing all windows
    """
    windows = listDir(klinesPath)
    windows.sort()

    return windows

def markets(window):
    """
    List all markets from a specific window

    Parameters
    ----------
        window (str): window name

    Returns
    ----------
        list: containing all markets for the window
    """
    markets = listDir(klinesPath + '/' + window)

    return markets

def listKlines(window, market):
    """
    List stored klines for a market in a specific window

    Parameters
    ----------
        window (str): window name
        market (str): market name

    Returns
    ----------
        list: containing all klines for the the specific market
    """
    klines = listDir(klinesPath + '/' + window + '/' + market)

    return klines

def loadKlines(window, market, interval):
    """
    Load klines for a market in a window

    Parameters
    ----------
        window (str): window name
        market (str): market name
        interval (str): the interval of klines to use

    Returns
    ----------
        pandas Dataframe
    """
    path = klinesPath + '/' + window + '/' + market
    klFile = 'kl' + interval

    try:
        df = pd.read_csv(path + '/' + klFile).drop('NaN', axis=1)
        return df

    except:
        return pd.DataFrame()
