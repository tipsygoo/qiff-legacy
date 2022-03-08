from filemanager import SystemCommand

from config.datamining.collect import MARKET_MOVES
from config.datamining.directories import MINING_DATA_PATH, KLINES_FOLDER


def createWindowDirWithCategories(markets, fistFrame, lastFrame):
    path = MINING_DATA_PATH + '/' + KLINES_FOLDER
    window = fistFrame + '-' + lastFrame

    if SystemCommand.MakeDirectory(window, path):
        flags = []

        for move in MARKET_MOVES:
            if SystemCommand.MakeDirectory(move, path + '/' + window):
                flags = [SystemCommand.MakeDirectory(market, path + '/' + window + '/' + move) for market in markets[move]]

        return window if all(flags) else False

    return False

def createWindowDirStructure(markets, fistFrame, lastFrame):
    path = MINING_DATA_PATH + '/' + KLINES_FOLDER
    window = fistFrame + '-' + lastFrame

    if SystemCommand.MakeDirectory(window, path):
        flags = [SystemCommand.MakeDirectory(market, path + '/' + window) for market in markets]

        return window if all(flags) else False

    return False
