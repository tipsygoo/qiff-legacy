def stage(sniffData):
    """
    Read trade stage from sniff information.

    Parameters
    ----------
        sniffData (dict): sniff information.

    Returns
    ----------
        int
    """
    return sniffData['trade']['stage']

def tradeType(sniffData):
    """
    Read trade stage from sniff information.

    Parameters
    ----------
        sniffData (dict): sniff information.

    Returns
    ----------
        int
    """
    return sniffData['trade']['type']

def asset(sniffData):
    """
    Read traded asset.

    Parameters
    ----------
        sniffData (dict): sniff information.

    Returns
    ----------
        str
    """
    return sniffData['trade']['asset']

def quantity(sniffData):
    """
    Read amount of the asset to be traded.

    Parameters
    ----------
        sniffData (dict): sniff information.

    Returns
    ----------
        float
    """
    return sniffData['trade']['quantity']

def baseprice(sniffData):
    """
    Read base price when trade was predicted.

    Parameters
    ----------
        sniffData (dict): sniff information.

    Returns
    ----------
        float
    """
    return sniffData['trade']['base_price']

def targetExitMode(sniffData):
    """
    Read target exit mode.

    Parameters
    ----------
        sniffData (dict): sniff information.

    Returns
    ----------
        str
    """
    return sniffData['trade']['target_exit_mode']

def trailFactor(sniffData):
    """
    Read current trail factor.

    Parameters
    ----------
        sniffData (dict): sniff information.

    Returns
    ----------
        int
    """
    return sniffData['trade']['trail_factor']

def target(sniffData):
    """
    Read trade target.

    Parameters
    ----------
        sniffData (dict): sniff information.

    Returns
    ----------
        float
    """
    return sniffData['trade']['target']

def stoploss(sniffData):
    """
    Read trade stoploss.

    Parameters
    ----------
        sniffData (dict): sniff information.

    Returns
    ----------
        float
    """
    return sniffData['trade']['stoploss']

def dragback(sniffData):
    """
    Read trade dragback.

    Parameters
    ----------
        sniffData (dict): sniff information.

    Returns
    ----------
        float
    """
    return sniffData['trade']['dragback']

def trailreset(sniffData):
    """
    Read trade trailreset.

    Parameters
    ----------
        sniffData (dict): sniff information.

    Returns
    ----------
        float
    """
    return sniffData['trade']['trailreset']

def thresholds(sniffData):
    """
    Read trade thresholds.

    (target, stoploss, dragback)

    Parameters
    ----------
        sniffData (dict): sniff information.

    Returns
    ----------
        (float, float, float, float)
    """
    target = sniffData['trade']['target']
    stoploss = sniffData['trade']['stoploss']
    dragback = sniffData['trade']['dragback']
    trailreset = sniffData['trade']['trailreset']

    return (target, stoploss, dragback, trailreset)
