from datetime import datetime as dt

from config.system.datetime import ISO_STRING
from config.exchange.binance import BINANCE_SERVER_MS_FACTOR


def create():
    """
    Create timestamp compatible with Binace's servers.

    Returns
    ----------
        str
    """
    return str(int(dt.now().timestamp() * BINANCE_SERVER_MS_FACTOR))

def todatetime(timestamp):
    """
    Convert Binance's server timestamp to datetime object.

    Parameters
    ----------
        timestamp (int): Binance server timestamp format

    Returns
    ----------
        datetime object
    """
    return dt.fromtimestamp(timestamp/BINANCE_SERVER_MS_FACTOR)

def isostring(timestamp):
    """
    Format Binance's server timestamp to datetime index string (ISO) to be used in pandas DataFrame.

    Parameters
    ----------
        timestamp (int): Binance server timestamp format

    Returns
    ----------
        str
    """
    return dt.fromtimestamp(timestamp/BINANCE_SERVER_MS_FACTOR).strftime(ISO_STRING)
