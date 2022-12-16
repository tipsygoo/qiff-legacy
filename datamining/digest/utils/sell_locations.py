import pandas as pd

from datamining.digest.utils.locations import keepMaxGainsPerOut, keepMaxLossPerOut

from config.datamining.digest import SELL_LOC_DISTANCE


def keepMaxLossPerOut(locsDf):
    """
    Keep the 'out' point with min percentage (%) and drop the rest

    Parameters
    ----------
        locsDf (pandas Dataframe): location information

    Returns
    ----------
        pandas Datafram
    """
    maxs = locsDf.groupby(['out']).min()['%'].values
    mask = locsDf['%'].isin(maxs)

    locsDf = locsDf[mask].drop_duplicates('out', keep='last').reset_index(drop=True)

    return locsDf

def createSellLocationsDf(df):
    """
    Drop nan values assign index to 'in' point and 'out' to new df 'out'

    Parameters
    ----------
        df (pandas Dataframe): points information

    Returns
    ----------
        pandas Datafram
    """
    df = df.dropna()
    sellLocsDf = pd.DataFrame({'in': df.index, 'out': df['out']}).reset_index(drop=True)
    sellLocsDf['out'] = sellLocsDf['out'].astype('int64')

    return sellLocsDf

def sellInOutPercent(kl, locsDf):
    """
    Calculate the % change of the 'out' point relative to the 'in' point

    Parameters
    ----------
        kl (pandas Dataframe): klines information
        locsDf (pandas Dataframe): locations information

    Returns
    ----------
        pandas Dataframe
    """
    ins = kl['Close Price'].iloc[locsDf['in'].values].reset_index(drop=True)
    outs = kl['Low Price'].iloc[locsDf['out'].values].reset_index(drop=True)

    locsDf['%'] = (outs/ins - 1) * -1

    return locsDf

def processSellLocations(kl, sellsDf):
    """
    Call functions to construct dataframe with sell locations

    Parameters
    ----------
        kl (pandas Dataframe): klines information
        sellsDf (pandas Dataframe): sell location information

    Returns
    ----------
        pandas Dataframe
    """
    sellLocsDf = createSellLocationsDf(sellsDf)
    sellLocsDf = sellInOutPercent(kl, sellLocsDf)
    sellLocsDf = keepMaxGainsPerOut(sellLocsDf)

    return sellLocsDf

def createSellLossLocationsDf(df):
    """
    Drop nan values and assign index to 'in' and 'out' to new 'out' columns

    Parameters
    ----------
        df (pandas Dataframe): sell points information

    Returns
    ----------
        pandas Dataframe
    """
    df = df.dropna()
    lossesDf = pd.DataFrame({'in': df.index, 'out': df['out']}).reset_index(drop=True)
    lossesDf['out'] = lossesDf['out'].astype('int64')

    return lossesDf

def sellLossInOutPercent(kl, locsDf):
    """
    Calculate the % change of the 'out' point relative to the 'in' point using 'High Price'

    Parameters
    ----------
        kl (pandas Dataframe): klines information
        locsDf (pandas Dataframe): locations information

    Returns
    ----------
        pandas Dataframe
    """
    ins = kl['Close Price'].iloc[locsDf['in'].values].reset_index(drop=True)
    outs = kl['High Price'].iloc[locsDf['out'].values].reset_index(drop=True)

    locsDf['%'] = (outs/ins - 1) * -1

    return locsDf

def processSellLossLocations(kl, lossesDf):
    """
    Call functions to construct dataframe with sell-loss locations

    Parameters
    ----------
        kl (pandas Dataframe): klines information
        lossesDf (pandas Dataframe): losses information

    Returns
    ----------
        pandas Dataframe
    """
    lossLocsDf = createSellLossLocationsDf(lossesDf)
    lossLocsDf = sellLossInOutPercent(kl, lossLocsDf)
    lossLocsDf = keepMaxLossPerOut(lossLocsDf)

    return lossLocsDf

def removeSellLossCloseToSellLocs(sellLocs, sellLoss):
    """
    Remove sell-loss locations which are relative close to sell points 

    Parameters
    ----------
        sellLocs (pandas Dataframe): Sell locations
        sellLoss (pandas Dataframe): Sell loss locations

    Returns
    ----------
        pandas Dataframe
    """
    for i in range(sellLocs.shape[0]):
        mask = (sellLoss['in'] > sellLocs.iloc[i]['in'] - SELL_LOC_DISTANCE) & (sellLoss['in'] < sellLocs.iloc[i]['in'] + SELL_LOC_DISTANCE)
        sellLoss = sellLoss[~mask]

    return sellLoss
