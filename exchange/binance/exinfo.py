from filesystem.io import readPickle

from config.exchange.binance import BINANCE_INFO_DIR


def symbols():
    """
    Load symbols information from file.

    Returns:
        dict
    """
    symbolsInfo = readPickle(BINANCE_INFO_DIR, 'symbols')

    return symbolsInfo

def exchange():
    """
    Load exchange information from file.

    Returns:
        dict
    """
    exchangeInfo = readPickle(BINANCE_INFO_DIR, 'exchange')

    return exchangeInfo

def marketFilters(market):
    """
    Load filters information for a specific market.

    Args:
        market (str): market name

    Returns:
        dict
    """
    symbolsInfo = readPickle(BINANCE_INFO_DIR, 'symbols')

    return symbolsInfo[market]['filters']

def marketPrecision(market):
    """
    Load precisions information for a specific market.

    Args:
        market (str): market name

    Returns:
        dict
    """
    symbolsInfo = readPickle(BINANCE_INFO_DIR, 'symbols')

    return symbolsInfo[market]['precisions']
