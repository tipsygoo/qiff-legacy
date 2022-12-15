import numpy as np
import pandas as pd

from datetime import datetime as dt

from filesystem.interface import makeDirectory
from sklearn.preprocessing import minmax_scale

from indices import features

from config.indices.sentiment import PRIME_MARKETS, PRIME_WEIGHT
from config.indices.lookahead import UP_LVGT_WEIGHT, DOWN_LVGT_WEIGHT
from config.indices.lookahead import UP_LVGT_MARKETS, DOWN_LVGT_MARKETS

from config.system.datetime import DATE_STRING
from config.indices.directories import LOOKAHEAD_INFO_DIR


def update(index, Cmt, markets, weights):
    """
    Update index dataframe with updated features values.

    Normalized component's information to construct index normalized-weighted
    "close price" and "vol adosc" features.

    Compute the rest of features by using index's normalized-weighted close price.

    Parameters
    ----------
        index (pandas DataFrame): the index dataset for a specific market type.
        Cmt (DictProxy): component's relevant information to construct index.
        markets (list): markets for the market type to analyze.
        weights (dict): the weight assigned for each market.

    Returns
    ----------
        pandas DataFrame
    """
    closePrices = [minmax_scale(Cmt[market]['Close Price'].values) * weights[market] for market in markets if not Cmt[market].empty]

    if len(closePrices) == len(markets):
        nwVolADOSCs = [features.nADOSC(Cmt[market]) * weights[market] for market in markets]

        minidx = min([*map(np.size, closePrices)])
        for price, volADOSC in zip(closePrices, nwVolADOSCs):
            if index.empty:
                index['nwCPRICE'] = price[-minidx:]
                index['nwVOL ADOSC'] = volADOSC[-minidx:]
            else:
                index['nwCPRICE'] += price[-minidx:]
                index['nwVOL ADOSC'] += volADOSC[-minidx:]

        features.idxEMA(index)
        features.idxRSI(index)
        features.idxMACD(index)

    return index

def create(Cmt):
    """
    Create a dataset with the necessary features to construct index.

    Parameters
    ----------
        Cmt (DictProxy): component's relevant information to construct index.

    Returns
    ----------
        dict
    """
    index = {
        'prime': pd.DataFrame(),
        'up-lvgt' : pd.DataFrame(),
        'down-lvgt': pd.DataFrame()
    }

    index['prime'] = update(index['prime'], Cmt, PRIME_MARKETS, PRIME_WEIGHT)
    index['up-lvgt'] = update(index['up-lvgt'], Cmt, UP_LVGT_MARKETS, UP_LVGT_WEIGHT)
    index['down-lvgt'] = update(index['down-lvgt'], Cmt, DOWN_LVGT_MARKETS, DOWN_LVGT_WEIGHT)

    return index

def dump(index):
    """
    Dump lookahead index information into a csv file.

    Parameters
    ----------
        index (dict): index's information per makerts type.
    """
    folder = dt.now().strftime(DATE_STRING)

    if makeDirectory(folder, LOOKAHEAD_INFO_DIR):
        for idx, df in index.items():
            df.to_csv(LOOKAHEAD_INFO_DIR + '/' + folder + '/' + idx, index=False)
