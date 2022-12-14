from config.exchange.binance import TRADING_FEE

from config.strategy.cft.trade import PROFIT_MARGIN, STOPLOSS_MARGIN, DRAGBACK_MARGIN
from config.strategy.cft.trade import MAX_TRAIL_FACTOR, DYNAMIC_TRAIL_STOP_MARGIN


def buythresholds(price):
    """
    Compute buy settlement-order thresholds.

    Parameters
    ----------
        price (float): base price of initial order.

    Returns
    ----------
        (float, float, float)
    """
    target = price * (1 - PROFIT_MARGIN + 2 * TRADING_FEE)
    stoploss = price * (1 + STOPLOSS_MARGIN + 2 * TRADING_FEE)
    dragback = price * (1 + DRAGBACK_MARGIN + 2 * TRADING_FEE)

    return (target, stoploss, dragback)

def sellthresholds(price):
    """
    Compute sell settlement-order thresholds.

    Parameters
    ----------
        price (float): base price of initial order.

    Returns
    ----------
        (float, float, float)
    """
    target = price * (1 + PROFIT_MARGIN + 2 * TRADING_FEE)
    stoploss = price * (1 - STOPLOSS_MARGIN + 2 * TRADING_FEE)
    dragback = price * (1 - DRAGBACK_MARGIN + 2 * TRADING_FEE)

    return (target, stoploss, dragback)

def trailthresholds(price, factor):
    """
    Compute sell trail settlement-order thresholds.

    Trail target is computed for all OCO order's limit price.
    Trail reset is computed for the 2nd factor.

    Parameters
    ----------
        price (float): base price of initial order.
        factor (int): current trail factor.

    Returns
    ----------
        (float, float, float)
    """
    trailtarget = price * (1 + (MAX_TRAIL_FACTOR + 0.5) * PROFIT_MARGIN + 2 * TRADING_FEE)
    trailreset = price * (1 + factor * PROFIT_MARGIN + 2 * TRADING_FEE)

    stoploss = price * (1 - STOPLOSS_MARGIN + 2 * TRADING_FEE)
    dragback = price * (1 - DRAGBACK_MARGIN + 2 * TRADING_FEE)

    return (trailtarget, trailreset, stoploss, dragback)

def trailreset(price, reset, factor):
    """
    Compute sell trail new thresholds after reaching a reset threshold.

    Parameters
    ----------
        reset (float): reached threshold.
        price (float): current asset price..
        factor (int): current trail factor.

    Returns
    ----------
        (float, float)
    """
    stoplimit = reset * (1 - DYNAMIC_TRAIL_STOP_MARGIN[factor])
    trailreset = price * (1 + (factor + 1) * PROFIT_MARGIN + 2 * TRADING_FEE)

    return (stoplimit, trailreset)
