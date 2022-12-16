import random

from datamining.digest.utils import window


def generateTestPair():
    """
    Generate a test window and market pair from random numbers

    Returns
    ----------
        (str, str)
    """
    windows = window.listAll()
    winIdx = random.randint(0, len(windows)-1)

    markets = window.markets(windows[winIdx])
    mktIdx = random.randint(0, len(markets)-1)

    return (windows[winIdx], markets[mktIdx])

def isPairAlreadyTested(control, window, market):
    """
    Checks if test pair already exsist in control variable

    Parameters
    ----------
        control (dict): Control lists per window as key
        window (str): Window name
        market (str): Market name
    
    Returns
    ----------
        bool
    """
    if window in control.keys():
        if market in control[window]:
            return True
    return False

def updateControl(control, window, market):
    """
    Updates control variable

    Parameters
    ----------
        control (dict): Control lists per window as key
        window (str): Window name
        market (str): Market name

    Returns
    ----------
        bool
    """
    if not window in control.keys():
        control[window] = [market]
    else:
        control[window] += [market]
    return control
