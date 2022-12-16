import pandas as pd

from datamining.digest.utils.locations import keepMaxGainsPerOut, keepMaxLossPerOut

from config.datamining.digest import POINTS_HEADERS


def formatBuyDataFrame(df):
    """
    Reset index and convert columns to numeric values.
    Store 'in' points as index values.
    Drop column if all are nan values (ie. all trail3 can be nan) and drop rows where all are nan.

    Parameters
    ----------
        df (pandas DataFrame): contains buy locations information

    Returns
    ----------
        pandas DataFrame
    """
    df = df.reset_index(drop=True)
    for header in POINTS_HEADERS['buy']:
        df[header] = pd.to_numeric(df[header])

    df.index = df['in']
    df = df[POINTS_HEADERS['buy']].dropna(how='all')
    df = df.dropna(how='all', axis=1)

    return df

def createBuyLocationsDf(df):
    """
    Assing columns: index to 'in', max across rows to 'out', max column id to 'type'

    Parameters
    ----------
        df (pandas DataFrame): contains location information

    Returns
    ----------
        pandas DataFrame
    """
    if not df.empty:
        buylocsDf = pd.DataFrame({'in': df.index, 'out': df.max(axis=1), 'type': df.idxmax(axis=1)}).reset_index(drop=True)
    else:
        buylocsDf = pd.DataFrame(columns=['in', 'out', 'type'])

    buylocsDf['out'] = buylocsDf['out'].astype('int64')

    return buylocsDf

def buyInOutPercent(kl, locsDf):
    """
    Calculate the % change of the 'out' point relative to the 'in' point

    Parameters
    ----------
        kl (pandas DataFrame): klines dataframe
        locsDf (pandas Dataframes): contains location information

    Returns
    ----------
        pandas DataFrame
    """
    ins = kl['Close Price'].iloc[locsDf['in'].values].reset_index(drop=True)
    outs = kl['High Price'].iloc[locsDf['out'].values].reset_index(drop=True)

    locsDf['%'] = outs/ins - 1

    return locsDf

def processBuyLocations(kl, buysDf):
    """
    Call functions to construct dataframe with buy locations

    Parameters
    ----------
        kl (pandas DataFrame): klines dataframe
        buysDf (pandas Dataframes): contains location information

    Returns
    ----------
        pandas DataFrame
    """
    buysDf = formatBuyDataFrame(buysDf)

    buylocsDf = createBuyLocationsDf(buysDf)
    buylocsDf = buyInOutPercent(kl, buylocsDf)
    buylocsDf = keepMaxGainsPerOut(buylocsDf)

    return buylocsDf

def createBuyLossLocationsDf(df):
    """
    Drop nan values and assign index to 'in' and 'loss' to 'out' columns

    Parameters
    ----------
        df (pandas DataFrame): contains location information

    Returns
    ----------
        pandas DataFrame
    """
    df = df.dropna()
    lossesDf = pd.DataFrame({'in': df.index, 'out': df['loss']}).reset_index(drop=True)
    lossesDf['out'] = lossesDf['out'].astype('int64')

    return lossesDf

def buyLossInOutPercent(kl, locsDf):
    """
    Calculate the % change of the 'out' point relative to the 'in' point using 'Low Price'

    Parameters
    ----------
        kl (pandas DataFrame): klines dataframe
        locsDf (pandas Dataframes): contains location information

    Returns
    ----------
        pandas DataFrame
    """
    ins = kl['Close Price'].iloc[locsDf['in'].values].reset_index(drop=True)
    outs = kl['Low Price'].iloc[locsDf['out'].values].reset_index(drop=True)

    locsDf['%'] = outs/ins - 1

    return locsDf

def processBuyLossLocations(kl, lossesDf):
    """
    Call functions to construct dataset with buy-loss locations

    Parameters
    ----------
        kl (pandas DataFrame): klines dataset
        lossesDf (pandas Dataframes): contains location information

    Returns
    ----------
        pandas DataFrame
    """
    lossLocsDf = createBuyLossLocationsDf(lossesDf)
    lossLocsDf = buyLossInOutPercent(kl, lossLocsDf)
    lossLocsDf = keepMaxLossPerOut(lossLocsDf)

    return lossLocsDf
