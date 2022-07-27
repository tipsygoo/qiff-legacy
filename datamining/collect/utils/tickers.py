import numpy as np
import pandas as pd

from filesystem.interface import listDir

from exchange.binance import exinfo
from dataframes import CreateDataFrame

from dataframe.processing import refinetickers, arrangetickers

from config.datamining.assets import QUOTE_ASSETS, BLACK_LIST

from config.datamining.directories import MINING_DATA_PATH, TICKERS_FOLDER

from config.datamining.collect import MARKET_MOVES
from config.datamining.collect import BUY_MOVE_TH, SELL_MOVE_TH, FLAT_MOVE_TH


tickersPath = MINING_DATA_PATH + '/' + TICKERS_FOLDER


def listTickers24h(sorted=True):
    """
    List all tickers stored in the designated directory. Sorted if flag is True

    Args:
        sorted (bool): Sort items in tickers list

    Returns:
        list
    """
    tickers = listDir(tickersPath)

    if sorted:
        tickers.sort()

    return tickers

def loadTickers24h(tickers):
    """
    Load tickers dataframe into a dictionary

    Args:
        tickers (list): List of tickers to be loaded as pandas DataFrame

    Returns:
        dict
    """
    tickers = {i:pd.read_csv(tickersPath + '/' + ticker) for i, ticker in enumerate(tickers)}

    return tickers

def processTickers24hDf(df):
    """
    Initialize tickers by applying adding columns to dataset and applying filters.

    Args:
        df (pandas DataFrame): 24h tickers dataset

    Returns:
        pandas DataFrame
    """
    df = arrangetickers.includeTradable(df, exinfo.symbols())
    df = arrangetickers.includeAssets(df, QUOTE_ASSETS)
    df = refinetickers.keepTradableMarkets(df)
    df = refinetickers.filterLowQuoteVolume(df, QUOTE_ASSETS)
    df = refinetickers.filterList(df, BLACK_LIST)

    return df

def dumpTickers24h(dumpTime):
    """
    Get tickers from API and store information as csv

    Args:
        dumpTime (datetime): Current time to name ticker file

    Returns:
        bool
    """
    df, submit = CreateDataFrame.Tickers24()

    if submit:
        fileName = dumpTime.strftime('%Y%m%d %H%M%S')
        df.to_csv(tickersPath + '/' + fileName, index=False)

        return True
    return False

def keepCommonSymbols(tickers):
    """
    Keep repeated symbols across all filtered tickers

    Args:
        tickers (dict): Contains all tickers frames for a window

    Returns:
        dict
    """
    symbols = tickers[0]['Symbol']

    for i in range(1, len(tickers.keys())):
        mask = symbols.isin(tickers[i]['Symbol'])
        symbols = symbols[mask]

    for key in tickers.keys():
        tickers[key] = tickers[key][tickers[key]['Symbol'].isin(symbols)].reset_index(drop=True)

    return tickers

def analyzeTickers24hWithCategories(tickers):
    """
    Compare price movement across tickers frames.
    Keep only those which reached a TH and classify them according to threashold.

    Args:
        tickers (dict): Contains all tickers frames for a window

    Return:
        dict
    """
    idxs = {move:[] for move in MARKET_MOVES}
    markets = {move:[] for move in MARKET_MOVES}

    for key in range(1, len(tickers.keys())):
        delta = tickers[key]['Last Price'] / tickers[0]['Last Price'] - 1

        idxs['buy'].append(np.where(delta >= BUY_MOVE_TH)[0])
        idxs['sell'].append(np.where(delta <= SELL_MOVE_TH)[0])
        idxs['flat'].append(np.where((delta >= FLAT_MOVE_TH[0]) & (delta <= FLAT_MOVE_TH[1]))[0])

    buyIdxs  = np.unique(np.concatenate(idxs['buy']))
    sellIdxs = np.unique(np.concatenate(idxs['sell']))
    flatIdxs = np.unique(np.concatenate(idxs['flat']))

    markets['buy']  = tickers[0].iloc[buyIdxs]['Symbol'].tolist()
    markets['sell'] = tickers[0].iloc[sellIdxs]['Symbol'].tolist()
    markets['flat'] = tickers[0].iloc[flatIdxs]['Symbol'].tolist()

    return markets

def analyzeTickers24h(tickers):
    """
    Compare price movement across tickers frames. Keep only those which reached a buy or sell threashold.

    Args:
        tickers (dict): Contains all tickers frames for a window

    Returns:
        list
    """
    idxs = {move:[] for move in MARKET_MOVES}

    for key in range(1, len(tickers.keys())):
        delta = tickers[key]['Last Price'] / tickers[0]['Last Price'] - 1

        idxs['buy'].append(np.where(delta >= BUY_MOVE_TH)[0])
        idxs['sell'].append(np.where(delta <= SELL_MOVE_TH)[0])

    mktsIdxs = np.unique(np.concatenate(idxs['buy'] + idxs['sell']))
    markets = tickers[0].iloc[mktsIdxs]['Symbol'].tolist()

    return markets
