from time import sleep

from binance import Binance
from dataframes import DataFrame

from filesystem.interface import listDir

from ktheaders import klinesOriginalHeaders

from config.datamining.collect import COLLECT_INTERVALS
from config.datamining.directories import MINING_DATA_PATH, KLINES_FOLDER

klinesPath = MINING_DATA_PATH + '/' + KLINES_FOLDER


def dumpKlinesWithCategories(window, markets, category):
    """
    Save klines dataframes as csv classified by categories

    Args:
        window (str): Directory name
        markets (list): List of markets
        category (str): Category name
    """
    for i, market in enumerate(markets):
        not i and i % 5 == 0 and sleep(25)
        print('...', category, market)

        for interval, limit in COLLECT_INTERVALS:
            response, submit = Binance.GetKlines(market, interval, limit)
            if submit:
                df = DataFrame.Construct(response, klinesOriginalHeaders)
                path = klinesPath + '/' + window + '/' + category + '/' + market
                fileName =  'kl' + interval 
                df.to_csv(path + '/' + fileName, index=False)

def dumpKlines(window, markets):
    """
    Save klines dataframes as csv

    Args:
        window (str): Directory name
        markets (list): List of markets
    """
    for i, market in enumerate(markets):
        not i and i % 10 == 0 and sleep(25)
        print('...', market)

        for interval, limit in COLLECT_INTERVALS:
            response, submit = Binance.GetKlines(market, interval, limit)
            if submit:
                df = DataFrame.Construct(response, klinesOriginalHeaders)
                path = klinesPath + '/' + window + '/' + market
                fileName =  'kl' + interval 
                df.to_csv(path + '/' + fileName, index=False)

def areKlinesComplete(window):
    """
    Iterates over markets in the window and verify if klines files are complete

    Args:
        window (str): Directory name
    """
    files = listDir(klinesPath + '/' + window)

    incompleteMarkets = set()
    for market in files:
        files = listDir(klinesPath + '/' + window + '/' + market)
        for interval, _ in COLLECT_INTERVALS:
            if 'kl'+interval not in files:
                incompleteMarkets.add(market)

    return incompleteMarkets
