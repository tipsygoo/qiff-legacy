import random
import numpy as np

from config.datamining.collect import FLAT_MARKETS_QTY


def reduceFlatMarkets(markets):
    """
    Reduces the total amount of markets without movement to FLAT_MARKETS_QTY

    Parameters
    ----------
        markets (dict):

    Returns
    ----------
        dict
    """
    mask = np.isin(markets['flat'], markets['buy'], invert=True) + np.isin(markets['flat'], markets['sell'], invert=True)
    markets['flat'] = markets['flat'][mask]
    totalMkts = len(markets['flat'])

    if totalMkts > FLAT_MARKETS_QTY:
        selected = random.sample(range(totalMkts), FLAT_MARKETS_QTY)
        markets['flat'] = np.take(np.asarray(markets['flat']), selected)

    return markets
