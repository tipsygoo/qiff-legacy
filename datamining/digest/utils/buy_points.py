import numpy as np

from config.datamining.digest import POINTS_HEADERS
from config.datamining.digest import AMP_STD_FACTOR


def removeTrailPointByLoss(buysDf, lossesDf):
    """
    Removes a trail point gain if it is preceded by a loss by adding a np.nan to the trail factor

    Parameters
    ----------
        buysDf (pandas DataFrame): contains buy location information
        lossesDf (pandas DataFrame): contains losses location information

    Returns
    ----------
        pandas DataFrame
    """
    buysDf = buysDf[buysDf < buysDf.shape[0]]

    for i, header in enumerate(POINTS_HEADERS['buy']):
        if i < len(POINTS_HEADERS['buy']) - 1:
            sub_df = buysDf[[header, POINTS_HEADERS['buy'][i+1]]].dropna(how='any')
            sub_df['idx'] = sub_df.index

            trail_df= sub_df[POINTS_HEADERS['buy'][i+1]].reset_index(drop=True)
            loss_df = lossesDf.iloc[sub_df[header]][POINTS_HEADERS['loss'][i+1]].reset_index(drop=True)

            mask = trail_df > loss_df
            mask.index = sub_df['idx']

            trailRemoveByLossIdx = buysDf.iloc[sub_df['idx']][POINTS_HEADERS['buy'][i+1]][mask].index

            for j in range(i, len(POINTS_HEADERS['buy']) - 1):
                buysDf.loc[trailRemoveByLossIdx, POINTS_HEADERS['buy'][j+1]] = np.nan

    return buysDf

def highAmplitudeFilter(kl, buysDf):
    """
    Removes in and out points based on the amplitude value of the point
    'in' points are removed if they are in a high amplitude event measure by the mean value
    'out' points are removed by adding np.nan if the point is in a high amplitude event measure by the std*factor

    Parameters
    ----------
        kl (pandas DataFrame): klines dataframe
        buysDf (pandas Dataframes): contains location information

    Returns
    ----------
        pandas DataFrame
    """
    buysDf['in'] = buysDf.index

    highAmpIdxsMean = np.where(kl['TRANGE'] > kl['TRANGE'].mean())[0]
    highAmpIdxsStd = np.where(kl['TRANGE'] > (AMP_STD_FACTOR * kl['TRANGE'].std()))[0]

    # Remove 'in' locations
    mask = buysDf.index.isin(highAmpIdxsMean)
    buysDf = buysDf[~mask]

    # Remove 'out' locations
    for header in reversed(POINTS_HEADERS['buy']):
        hmask = buysDf[header].isin(highAmpIdxsStd)
        buysDf.loc[hmask, header] = np.nan

    return buysDf

def aboveIndicatorFilter(kl, buysDf):
    """
    Keep only buy points below the lower bollinger band indicator

    Parameters
    ----------
        kl (pandas DataFrame): klines dataframe
        buysDf (pandas Dataframes): contains location information

    Returns
    ----------
        pandas DataFrame
    """
    idxs = buysDf.index.values
    mask = (kl['Close Price'].iloc[idxs] < kl['BBAND LOWER'].iloc[idxs]).values

    return buysDf[mask]
