from filemanager import SystemCommand

from config.datamining.collect import MARKET_MOVES
from config.datamining.directories import MINING_DATA_PATH, KLINES_FOLDER

klPath = MINING_DATA_PATH + '/' + KLINES_FOLDER


def createWindowDirWithCategories(markets, firstFrame, lastFrame):
    """
    Create a directory with categories as subdirectories
    and the market directory at the lowest level.

    Args:
        markets (dict): Markets classified by market move
        firstFrame (str): Date (name) of first ticker frame
        lastFrame (str): Date (name) of last ticker frame 

    Returns:
        str | bool: window name or directory creation flag
    """
    window = firstFrame + '-' + lastFrame

    if SystemCommand.MakeDirectory(window, klPath):
        flags = []

        for move in MARKET_MOVES:
            if SystemCommand.MakeDirectory(move, klPath + '/' + window):
                flags = [SystemCommand.MakeDirectory(market, klPath + '/' + window + '/' + move) for market in markets[move]]

        return window if all(flags) else False

    return False

def createWindowDirStructure(markets, firstFrame, lastFrame):
    """
    Create a directory with a market directory as subdirectory

    Args:
        markets (list): All markets names
        firstFrame (str): Date (name) of first ticker frame
        lastFrame (str): Date (name) of last ticker frame 

    Returns:
        str | bool: window name or directory creation flag
    """
    window = firstFrame + '-' + lastFrame

    if SystemCommand.MakeDirectory(window, klPath):
        flags = [SystemCommand.MakeDirectory(market, klPath + '/' + window) for market in markets]

        return window if all(flags) else False

    return False

def removeMarketsWithIncompleteData(window, markets):
    """
    Iterats over markets to remove folders created buy don't contain complete information

    Args:
        window (str): Directory name
        markets (list): All markets names 
    """
    cwd = klPath + '/' + window

    for market in markets:
        SystemCommand.RemoveFolderRecursively(market, cwd)
