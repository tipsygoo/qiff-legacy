def safeDivision(x, y):
    """
    Avoid division by cero error.

    Args:
        x (float): numerator
        y (float): denominator

    Returns:
        float
    """

    return x/y if y else 0.0

def truncate(n , decimals):
    """
    Remove decimals from number n.

    Args:
        n (float): number to remove decimals from
        decimals (int): amount of decimals to keep

    Returns:
        float | int
    """
    multiplier = 10 ** decimals
    number = int(n * multiplier) / multiplier

    return number if decimals > 0 else int(number)

def tradable(market, exchange):
    """
    Detect if market is tradable in exchange.

    Args:
        market (str): name of the market
        exchange (dict): exchange information

    Returns:
        bool
    """
    try:
        return True if exchange[market]['status'] == 'TRADING' else False
    except:
        return False

def lvgt(market):
    """
    Find if market is special laveraged token. True if market contains the strings 'UPUSDT' or 'DOWNUSDT'.

    Args:
        market (str): name of the market

    Returns:
        bool
    """
    return  market.find('UPUSDT') != -1 or market.find('DOWNUSDT') != -1
