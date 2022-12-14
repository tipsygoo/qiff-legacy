from filesystem.io import writePickle

from config.exchange.binance import BINANCE_INFO_DIR
from config.exchange.kucoin import KUCOIN_INFO_DIR


def binanceSymbols(parsedInfo):
    """
    Store exchange symbols information.

    Parameters
    ----------
        parsedInfo (dict): parsed exchange symbols information
    """
    writePickle(BINANCE_INFO_DIR, 'symbols', parsedInfo)

def binanceExchangeData(parsedInfo):
    """
    Store exchange information.

    Parameters
    ----------
        parsedInfo (dict): parsed exchange information
    """
    writePickle(BINANCE_INFO_DIR, 'exchange', parsedInfo)

def kucoinSymbols(parsedInfo):
    """
    Store exchange symbols information.

    Parameters
    ----------
        parsedInfo (dict): parsed exchange symbols information
    """
    writePickle(KUCOIN_INFO_DIR, 'symbols', parsedInfo)
