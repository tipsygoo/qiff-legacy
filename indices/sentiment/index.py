import numpy as np
import pandas as pd

from sklearn.preprocessing import minmax_scale

from indices import features

from config.indices.sentiment import PRIME_MARKETS, PRIME_WEIGHT


def create(Cmt):
    """
    Create a dataset with the necessary features to construct index.

    Update index dataframe with updated features values.

    Normalized component's information to construct index normalized-weighted
    "close price" and "vol adosc" features.

    Compute the rest of features by using index's normalized-weighted close price.

    Parameters
    ----------
        Cmt (DictProxy): component's relevant information to construct index.

    Returns
    ----------
        pandas DataFrame
    """
    index = pd.DataFrame()

    prices = [minmax_scale(Cmt[market]['Close Price'].values) * PRIME_WEIGHT[market] for market in PRIME_MARKETS if not Cmt[market].empty]

    if len(prices) == len(PRIME_MARKETS):
        minidx = min([*map(np.size, prices)])

        for price in prices:
            if index.empty:
                index['nwCPRICE'] = price[-minidx:]
            else:
                index['nwCPRICE'] += price[-minidx:]

        features.idxEMA(index)
        features.idxMACD(index)

    return index
