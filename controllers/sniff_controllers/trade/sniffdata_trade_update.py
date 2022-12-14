def stage(sniffData, increment=1):
    """
    Increment trade stage by increment amount.

    Parameters
    ----------
        sniffData (dict): sniff information.
        increment (int): steps to increment, default 1
    """
    sniffData['trade']['stage'] += increment

def tradeType(sniffData, _type):
    """
    Update trade type.

    Parameters
    ----------
        sniffData (dict): sniff information.
        _type (str): type of trade.
    """
    sniffData['trade']['type'] = _type

def asset(sniffData, asset):
    """
    Update traded asset.

    Parameters
    ----------
        sniffData (dict): sniff information.
        asset (str): name of the asset to be traded.
    """
    sniffData['trade']['asset'] = asset

def quantity(sniffData, quantity):
    """
    Update amount of the asset to be traded.

    Parameters
    ----------
        sniffData (dict): sniff information.
        quantity (float): amount to be traded.
    """
    sniffData['trade']['quantity'] = quantity

def baseprice(sniffData, price):
    """
    Update amount to be traded for the traded asset.

    Parameters
    ----------
        sniffData (dict): sniff information.
        price (float): amount to be traded.
    """
    sniffData['trade']['base_price'] = price

def targetExitMode(sniffData, mode):
    """
    Update target exit mode.

    Parameters
    ----------
        sniffData (dict): sniff information.
        mode (str): exit mode when trade reaches a target.
    """
    sniffData['trade']['target_exit_mode'] = mode

def trailFactor(sniffData, increment = 1):
    """
    Increment trail factor.

    Parameters
    ----------
        sniffData (dict): sniff information.
        increment (int): amount to increment the trail factor.
    """
    sniffData['trade']['trail_factor'] += increment

def target(sniffData, threshold):
    """
    Update trade target value.

    Parameters
    ----------
        sniffData (dict): sniff information.
        threshold (str): threshold to consider a trade in profit.
    """
    sniffData['trade']['target'] = threshold

def stoploss(sniffData, threshold):
    """
    Update trade stoploss value.

    Parameters
    ----------
        sniffData (dict): sniff information.
        threshold (str): threshold to consider a trade in loss.
    """
    sniffData['trade']['stoploss'] = threshold

def dragback(sniffData, threshold):
    """
    Update trade dragback value.

    Parameters
    ----------
        sniffData (dict): sniff information.
        threshold (str): threshold to consider a trade in dragback state.
    """
    sniffData['trade']['dragback'] = threshold

def trailreset(sniffData, threshold):
    """
    Update trade trailreset value.

    Parameters
    ----------
        sniffData (dict): sniff information.
        threshold (str): threshold to trigger a trail reset.
    """
    sniffData['trade']['trailreset'] = threshold
