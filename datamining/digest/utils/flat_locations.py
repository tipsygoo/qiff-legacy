import numpy as np
import pandas as pd


def formatFlatSegsDataFrame(df):
    """
    Save df index information into 'init' column, drop nan values and reset index

    Parameters
    ----------
        df (pandas Dataframe): contains flat locations information

    Returns
    ----------
        pandas Dataframe
    """
    df['init'] = df.index
    df = df.dropna().reset_index(drop=True)

    return df

def mergeSegmentsIntoLocationDf(df):
    """
    Detect consecutive 'init', 'end' points (segments) and exctract a unique ('in', 'out') data pair

    Parameters
    ----------
        df (pandas Dataframe): contains flat locations information

    Returns
    ----------
        pandas Dataframe
    """
    dff  = np.diff(df['init'].values)
    fdff = np.where(dff == 1, 1, 0)
    fdff = np.insert(fdff, 0, 0)

    dff2  = np.diff(df['end'].values)
    fdff2 = np.where(dff2 == 1, 1, 0)
    fdff2 = np.insert(fdff2, fdff2.size, 0)

    df['init_idx'] = fdff
    df['end_idx']= fdff2

    initMask = df['init_idx'].isin([0])
    endMask  = df['end_idx'].isin([0])

    flatLocsDf = pd.DataFrame({'in': df['init'][initMask].values, 'out': df['end'][endMask].values})
    flatLocsDf['out'] = flatLocsDf['out'].astype('int64')    

    return flatLocsDf.reset_index(drop=True)

def removeLocationsWithInPoints(buyDf, sellDf, flatDf):
    """
    Remove a flat location if a buy or sell point is found inside the segment

    Parameters
    ----------
        df (pandas Dataframe): contains flat locations information

    Returns
    ----------
        pandas Dataframe
    """
    mask = np.full(flatDf.shape[0], True)

    for i, row in flatDf.iterrows():
        s = row['in'] ; e = row['out']

        buyFlag = buyDf['in'].isin(range(s, e+1)).any()
        sellFlag= sellDf['in'].isin(range(s, e+1)).any()
        mask[i] = buyFlag or sellFlag

    return flatDf[~mask].reset_index(drop=True)

def removeLocationsNotTouchingIndicator(klDf, flatDf):
    """
    Remove a flat location if no point doesn't touch the mid Bollinger band value

    Parameters
    ----------
        klDf (pandas Dataframe): klines data
        flatDf (pandas Dataframe): contains flat locations information

    Returns
    ----------
        pandas Dataframe
    """
    mask = np.full(flatDf.shape[0], True)

    for i, row in flatDf.iterrows():
        s = row['in'] ; e = row['out']

        downFlag = (klDf['Close Price'].iloc[s:e] < klDf['BBAND MID'].iloc[s:e]).all()
        upFlag = (klDf['Close Price'].iloc[s:e] > klDf['BBAND MID'].iloc[s:e]).all()
        mask[i] = downFlag or upFlag

    return flatDf[~mask].reset_index(drop=True)

def pointCloserToIndicator(klDf, flatDf):
    """
    Extract the point closest to the min Bollinger band value

    Parameters
    ----------
        klDf (pandas Dataframe): klines data
        flatDf (pandas Dataframe): contains flat locations information
    
    Returns
    ----------
        pandas Dataframe
    """
    ptn = np.zeros(flatDf.shape[0])

    for i, row in flatDf.iterrows():
        s=row['in'] ; e=row['out']

        minDistance = abs(klDf['Close Price'].iloc[s:e] - klDf['BBAND MID'].iloc[s:e]).min()
        mask = abs(klDf['Close Price'].iloc[s:e] - klDf['BBAND MID'].iloc[s:e]) == minDistance        
        point = np.where(mask == True)[0][0]
        ptn[i] = s+point

    flatDf['ptn'] = ptn
    flatDf['ptn'] = flatDf['ptn'].astype('int64')

    return flatDf.drop_duplicates('ptn').reset_index(drop=True)

def flatInOutPercent(klDf, flatDf):
    """
    Calculate the % change of the 'out' point relative to the 'in' point

    Parameters
    ----------
        klDf (pandas Dataframe): klines data
        flatDf (pandas Dataframe): contains flat locations information

    Returns
    ----------
        pandas Dataframe
    """
    ins = klDf['Close Price'].iloc[flatDf['in'].values].reset_index(drop=True)
    outs = klDf['Close Price'].iloc[flatDf['out'].values].reset_index(drop=True)

    flatDf['%'] = (outs/ins - 1) * -1

    return flatDf

def processFlatLocations(klDf, buyDf, sellDf, flatSegsDf):
    """
    Call functions to create a dataframe with flat locations information

    Parameters
    ----------
        klDf (pandas Dataframe): klines data
        buyDf (pandas Dataframe): buy locations information
        sellDf (pandas Dataframe): sell location information
        flatSegsDf (padnas Dataframe): flat segments information

    Returns
    ----------
        pandas Dataframe
    """
    flatSegsDf = formatFlatSegsDataFrame(flatSegsDf)

    flatLocsDf = mergeSegmentsIntoLocationDf(flatSegsDf)
    flatLocsDf = removeLocationsWithInPoints(buyDf, sellDf, flatLocsDf)
    flatLocsDf = removeLocationsNotTouchingIndicator(klDf, flatLocsDf)
    flatLocsDf = pointCloserToIndicator(klDf, flatLocsDf)
    flatLocsDf = flatInOutPercent(klDf, flatLocsDf)

    return flatLocsDf
