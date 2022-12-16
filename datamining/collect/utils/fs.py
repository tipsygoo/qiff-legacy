from filesystem.interface import makeDirectory, removeFolderRecursively

from config.datamining.collect import MARKET_MOVES
from config.datamining.directories import MINING_DATA_PATH, KLINES_FOLDER

klPath = MINING_DATA_PATH + '/' + KLINES_FOLDER


def createWindowDirWithCategories(markets, firstFrame, lastFrame):
    """
    Create a directory with categories as subdirectories
    and the market directory at the lowest level.

    Parameters
    ----------
        markets (dict): Markets classified by market move
        firstFrame (str): Date (name) of first ticker frame
        lastFrame (str): Date (name) of last ticker frame 

    Returns
    ----------
        str: window directory name
    """
    window = firstFrame + '-' + lastFrame

    if makeDirectory(window, klPath):
        flags = []

        for move in MARKET_MOVES:
            if makeDirectory(move, klPath + '/' + window):
                flags = [makeDirectory(market, klPath + '/' + window + '/' + move) for market in markets[move]]

        return window if all(flags) else None

    return None

def createWindowDirStructure(markets, firstFrame, lastFrame):
    """
    Create a directory with a market directory as subdirectory

    Parameters
    ----------
        markets (list): All markets names
        firstFrame (str): Date (name) of first ticker frame
        lastFrame (str): Date (name) of last ticker frame 

    Returns
    ----------
        str: window directory name
    """
    window = firstFrame + '-' + lastFrame

    if makeDirectory(window, klPath):
        flags = [makeDirectory(market, klPath + '/' + window) for market in markets]

        return window if all(flags) else None

    return None

def removeMarketsWithIncompleteData(window, markets):
    """
    Iterats over markets to remove folders created buy don't contain complete information

    Parameters
    ----------
        window (str): Directory name
        markets (list): All markets names 
    """
    cwd = klPath + '/' + window

    for market in markets:
        removeFolderRecursively(market, cwd)
