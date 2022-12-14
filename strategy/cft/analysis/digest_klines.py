def lastprice(klines):
    """
    Get last price (close price) from klines.

    Parameters
    ----------
        klines (pandas DataFrame): sniff's klines.
    
    Returns
    ----------
        float
    """
    lastPrice = klines['Close Price'].iloc[-1]

    return lastPrice
