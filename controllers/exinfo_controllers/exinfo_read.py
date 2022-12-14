from filesystem.io import readPickle

from config.exchange.binance import BINANCE_INFO_DIR
from config.exchange.kucoin import KUCOIN_INFO_DIR


def binanceSymbols():
    """
    Load exchange symbols information from file.

    Returns
    ----------
        dict
    """
    symbolsInfo = readPickle(BINANCE_INFO_DIR, 'symbols')

    return symbolsInfo

def binanceExchangeData():
    """
    Load exchange information from file.

    Returns
    ----------
        dict
    """
    exchangeInfo = readPickle(BINANCE_INFO_DIR, 'exchange')

    return exchangeInfo

def kucoinSymbols():
    """
    Load exchange symbols information from file.

    Returns
    ----------
        dict
    """
    symbolsInfo = readPickle(KUCOIN_INFO_DIR, 'symbols')

    return symbolsInfo
