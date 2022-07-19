import time
from datetime import datetime as dt

from config.datetime import ISO_STRING


def create():
    """
    Create timestamp compatible with Binace's servers.

    Returns:
        int
    """
    return int(time.time() * 1000)

def toDatetime(timestamp):
    """
    Converts Binance's server timestamp to datetime object.

    Args:
        timestamp (int): Binance server timestamp format

    Returns:
        datetime object
    """
    return dt.fromtimestamp(timestamp/1000)

def toDatetimeIndex(timestamp):
    """
    Format Binance's server timestamp to datetime index string (ISO) to be used in pandas DataFrame.

    Args:
        timestamp (int): Binance server timestamp format

    Returns:
        str
    """
    return dt.fromtimestamp(timestamp/1000).strftime(ISO_STRING)
