import numpy as np
import pandas as pd

from config.datamining.digest import POINTS_HEADERS
from config.datamining.digest import TRAIL_FACTOR, TRAIL_STOP_MARGIN
from config.datamining.digest import BUY_MARGIN, BUY_MAX_WAIT
from config.datamining.digest import SELL_MARGIN, SELL_STOP_MARGIN, SELL_MAX_WAIT, SM_REDOX_FACTOR
from config.datamining.digest import FLAT_MARGINS, FLAT_MIN_DURATION


def recursiveLossPoints(df, n):
    """
    For the n 'Close Price' find a point where 'Low Price' reaches the stop margin
    and assigns the nearest point to n

    Parameters
    ----------
        df (pandas Dataframe): klines information
        n (int): n point of the interation

    Returns
    ----------
        dict: containing the trail factor [1,2,3..] as a key and the point it encounter a loss
    """
    outPoints = {factor:np.nan for factor in TRAIL_FACTOR}

    for i, stopMargin in enumerate(TRAIL_STOP_MARGIN):
        lossPoint = np.where(df['Low Price'] / df.iloc[n]['Close Price'] - 1 <= stopMargin)[0]
        lossPoint = lossPoint[lossPoint > n]

        if lossPoint.size != 0:
            outPoints[i+1] = lossPoint.min()

    return outPoints

def recursiveTrailGains(df, n):
    """
    For the n 'Close Price' find a point where 'High Price' reaches the buy margin * trail factor
    and assigns the nearest points to n to the corresponding trail.

    Parameters
    ----------
        df (pandas Dataframe): klines information
        n (int): n point of the interation

    Returns
    ----------
        dict: containing the gain point for each trail factor [1,2,3..]
    """
    outPoints = {factor:np.nan for factor in TRAIL_FACTOR}

    for factor in TRAIL_FACTOR:
        gainPoints = np.where(df['High Price'] / df.iloc[n]['Close Price'] - 1 >= factor * BUY_MARGIN)[0]
        gainPoints = gainPoints[gainPoints > n]

        if (gainPoints.size != 0) and (gainPoints.min()-n < BUY_MAX_WAIT):
            outPoints[factor] = gainPoints.min()

    return outPoints

def removeBuyPointByLoss(buyPoints, lossPoints):
    """
    If there is a loss points before the buy point the buy point is removed by a nan value

    Parameters
    ----------
        buyPoints (dict): contains buy points 
        lossPoints (dict): contains loss points

    Returns
    ----------
        dict: with buy points
    """
    factors = list(buyPoints.keys())
    factor = factors[0] if factors else False

    if factor in lossPoints.keys():
        if lossPoints[factor] < buyPoints[factor]:
            return {factor:np.nan for factor in TRAIL_FACTOR}

    return buyPoints

def findSellPoints(df, n, margin=SELL_MARGIN):
    """
    For the n 'Close Price' find a point where 'Low Price' reaches the sell margin 
    and assign the nearest point to n.

    Parameters
    ----------
        df (pandas Dataframe): kline information
        n (int): n point of the interation
        margin (float): margin to consider a sell

    Returns
    ----------
        float, float
    """
    tradePoints = np.where(df['Low Price'] / df.iloc[n]['Close Price'] - 1 <= margin)[0]
    tradePoints = tradePoints[tradePoints > n]

    outPoint = tradePoints.min() if (tradePoints.size != 0) and (tradePoints.min()-n < SELL_MAX_WAIT) else np.nan

    lossPoints = np.where(df['High Price'] / df.iloc[n]['Close Price'] - 1 >= SELL_STOP_MARGIN)[0]
    lossPoints = lossPoints[lossPoints > n]

    lossPoint = lossPoints.min() if (lossPoints.size !=0) and (lossPoints.min()-n < SELL_MAX_WAIT) else np.nan

    return outPoint, lossPoint

def findFlatSegment(df,n):
    """
    For the n 'Close Price' find a segment where points are in between flat margins.
    Assign the index for the end of segment if iquals to the min duration.

    Parameters
    ----------
        df (pandas Dataframe): kline information
        n (int): n point of the interation

    Returns
    ----------
        nan or int
    """
    flatPoints = np.where((df['Low Price'] / df.iloc[n]['Close Price'] - 1 >= FLAT_MARGINS[0]) & (df['High Price'] / df.iloc[n]['Close Price'] - 1 <= FLAT_MARGINS[1]))[0]
    flatPoints = flatPoints[flatPoints >= n]
    end = n+FLAT_MIN_DURATION

    if n in flatPoints and end in flatPoints:
        if np.where(flatPoints == end)[0][0] == FLAT_MIN_DURATION:
            return flatPoints[FLAT_MIN_DURATION]

    return np.nan

def findTradePoints(df, n):
    """
    Analyze tradepoints for the current value of n

    Parameters
    ----------
        df (pandas Dataframe): klines information
        n (int): n point of the iteration

    Returns
    ----------
        (pandas Dataframe, pandas Dataframe, pandas Dataframe, pandas Dataframe, pandas Dataframe)
    """
    lossPoints = recursiveLossPoints(df, n)

    buyPoints = recursiveTrailGains(df, n)
    buyPoints = removeBuyPointByLoss(buyPoints, lossPoints)

    sellTradePoints, sellLossPoints = findSellPoints(df, n)

    flatSegment = findFlatSegment(df, n)

    return (buyPoints, sellTradePoints, lossPoints, sellLossPoints, flatSegment)

def tradePoints(df):
    """
    Create tradepoints dataframes

    Parameters
    ----------
        df (pandas Dataframe): kline information

    Returns
    ----------
        pandas Dataframe, pandas Dataframe, pandas Dataframe, pandas Dataframe , pandas Dataframe
    """
    buysDf  = pd.DataFrame(columns=POINTS_HEADERS['buy'])
    lossesDf = pd.DataFrame(columns=POINTS_HEADERS['loss'])
    sellsDf = pd.DataFrame(columns=POINTS_HEADERS['sell'])
    sellLossesDf = pd.DataFrame(columns=POINTS_HEADERS['sell'])
    flatSegsDf = pd.DataFrame(columns=POINTS_HEADERS['flat'])

    for n in range(df.shape[0] - 1):
        buys, sells, losses, sellLoss, flatSegs = findTradePoints(df, n)

        buysDf = pd.concat([buysDf, pd.DataFrame([buys.values()], columns=POINTS_HEADERS['buy'])])
        lossesDf = pd.concat([lossesDf, pd.DataFrame([losses.values()], columns=POINTS_HEADERS['loss'])])
        sellsDf = pd.concat([sellsDf, pd.DataFrame([sells], columns=POINTS_HEADERS['sell'])])
        sellLossesDf = pd.concat([sellLossesDf, pd.DataFrame([sellLoss], columns=POINTS_HEADERS['sell'])])
        flatSegsDf = pd.concat([flatSegsDf, pd.DataFrame([flatSegs], columns=POINTS_HEADERS['flat'])])

    buysDf = buysDf.reset_index(drop=True)
    sellsDf= sellsDf.reset_index(drop=True)
    lossesDf= lossesDf.reset_index(drop=True)
    sellLossesDf= sellLossesDf.reset_index(drop=True)
    flatSegsDf= flatSegsDf.reset_index(drop=True)

    return buysDf, sellsDf, lossesDf, sellLossesDf, flatSegsDf

def onlySellPoints(df):
    """
    Creates sells tradepoints dataframe only

    Parameters
    ----------
        df (pandas Dataframe): klines interval

    Returns
    ----------
        pandas Dataframe
    """
    sellsDf = pd.DataFrame(columns=POINTS_HEADERS['sell'])

    for n in range(df.shape[0] - 1):
        sells, _ = findSellPoints(df, n, margin=SELL_MARGIN/SM_REDOX_FACTOR)
        sellsDf = pd.concat([sellsDf, pd.DataFrame([sells], columns=POINTS_HEADERS['sell'])])

    sellsDf= sellsDf.reset_index(drop=True)

    return sellsDf
