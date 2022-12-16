import numpy as np
from sklearn.preprocessing import minmax_scale, maxabs_scale

from datamining.digest.utils import scaling
from datamining.digest.utils.features import addAltMetricsToNormValues, alternativeMetrics

from config.datamining.features import NORM_TRAILPNT_HEADROOM
from config.datamining.features import PRICE_INDI, INDEX_INDI, CYCLIC_INDI, PATTERNS
from config.datamining.features import TRAIL_TIMES, TRAIL_PRICE, TRAIL_INDEX, TRAIL_CYCLIC
from config.datamining.features import ALT_METRICS_TBN


def priceIndicators(lKl, hKl, tradepoints):
    """
    Normalize price-related indicators using a custom MinMaxScaling function.
    It uses higher interval kline data to get high and lower prices in the past few days to use them as reference across all indicators.

    Parameters
    ----------
        lKl (pandas DataFrame): Market's klines for the lower interval
        hKl (pandas DataFrame): Market's klines for a higher interval
        tradepoints (iterable): Contains the tradepoints extracted for a specific market

    Returns
    ----------
        dict: With feature as a key and pnt's normalized value as a value
    """
    normValues = {indi:[] for indi in PRICE_INDI}

    for pnt in tradepoints:
        lowPrice, highPrice = scaling.priceReference(pnt, lKl, hKl)
        for indi in PRICE_INDI:
            normValues[indi].append(scaling.MinMaxScaling(lKl[indi][pnt], lowPrice, highPrice))
    return normValues

def indexIndicators(kl, tradepoints):
    """
    Normalize non zero-centered indicators using minmax_scale function

    Parameters
    ----------
        kl (pandas DataFrame): Market's klines for base interval (the lower interval)
        tradepoints (iterable): Contains the tradepoints extracted for a specific market

    Returns
    ----------
        dict: With feature as a key and pnt's normalized value as a value
    """
    normValues = {indi:[] for indi in INDEX_INDI}
    # Alternative metrics
    addAltMetricsToNormValues(normValues, INDEX_INDI)
    stdMetrics, meanMetrics = alternativeMetrics(INDEX_INDI)

    for pnt in tradepoints:
        for indi in INDEX_INDI:
            normValues[indi].append(minmax_scale(kl[indi][:pnt+1])[pnt])

        # Alternative metrics
        for metric in stdMetrics:
            n = ALT_METRICS_TBN[metric]
            normValues[metric].append(minmax_scale(kl[indi][:pnt+1])[pnt-n:pnt+1].std())
        for metric in meanMetrics:
            n = ALT_METRICS_TBN[metric]
            normValues[metric].append(minmax_scale(kl[indi][:pnt+1])[pnt-n:pnt+1].mean())

    return normValues

def cyclicIndicators(kl, tradepoints):
    """
    Normalize zero-centered indicators using maxabs_scale function

    Parameters
    ----------
        kl (pandas DataFrame): Market's klines for base interval (the lower interval)
        tradepoints (iterable): Contains the tradepoints extracted for a specific market

    Returns
    ----------
        dict: With feature as a key and pnt's normalized value as a value
    """
    normValues = {indi:[] for indi in CYCLIC_INDI}
    # Alternative metrics
    addAltMetricsToNormValues(normValues, CYCLIC_INDI)
    stdMetrics, meanMetrics = alternativeMetrics(CYCLIC_INDI)

    for pnt in tradepoints:
        for indi in CYCLIC_INDI:
            normValues[indi].append(maxabs_scale(kl[indi][:pnt+1])[pnt])

        # Alternative metrics
        for metric in stdMetrics:
            n = ALT_METRICS_TBN[metric]
            normValues[metric].append(maxabs_scale(kl[indi][:pnt+1])[pnt-n:pnt+1].std())
        for metric in meanMetrics:
            n = ALT_METRICS_TBN[metric]
            normValues[metric].append(maxabs_scale(kl[indi][:pnt+1])[pnt-n:pnt+1].mean())

    return normValues

def patterns(kl, tradepoints):
    """
    Normalize patterns' result values with maxabs_scale function. Keeps value of previous closed point before pnt

    Parameters
    ----------
        kl (pandas DataFrame): Market's klines for base interval (the lower interval)
        tradepoints (iterable): Contains the tradepoints extracted for a specific market

    Returns
    ----------
        pandas DataFrame: Tradepoints dataframe is updated with normalized indicators values
    """
    normValues = {pat:[] for pat in PATTERNS}

    for pnt in tradepoints:
        for pat in PATTERNS:
            normValues[pat].append(maxabs_scale(kl[pat])[pnt-1])
    return normValues

def appendValuesToDataFrame(tradepoints, normValues, features):
    """
    Adds normalized data to the corresponding tradepoints dataframe

    Parameters
    ----------
        tradepoints (pandas DataFrame): Contains the tradepoints extracted for a specific market
        normValues (dict): Normalized values per each feature
        features (dict): Features to be proccesed 
    """
    stdMetrics, meanMetrics = alternativeMetrics(features)

    for feature, nfeature in features.items():
        tradepoints[nfeature] = normValues[feature]
    # Alternative metrics
    for metric in stdMetrics:
        tradepoints[metric] = normValues[metric]
    for metric in meanMetrics:
        tradepoints[metric] = normValues[metric]

def appendPriceIndicators(tradepoints, normValues):
    """
    Calls appendValuesToDataFrame with PRICE_INDI as features

    Parameters
    ----------
        tradepoints (pandas DataFrame): Contains the tradepoints extracted for a specific market
        normValues (dict): Normalized values per each feature
    """
    appendValuesToDataFrame(tradepoints, normValues, PRICE_INDI)

def appendIndexIndicators(tradepoints, normValues):
    """
    Calls appendValuesToDataFrame with INDEX_INDI as features

    Parameters
    ----------
        tradepoints (pandas DataFrame): Contains the tradepoints extracted for a specific market
        normValues (dict): Normalized values per each feature
    """
    appendValuesToDataFrame(tradepoints, normValues, INDEX_INDI)

def appendCyclicIndicators(tradepoints, normValues):
    """
    Calls appendValuesToDataFrame with CYCLIC_INDI as features

    Parameters
    ----------
        tradepoints (pandas DataFrame): Contains the tradepoints extracted for a specific market
        normValues (dict): Normalized values per each feature
    """
    appendValuesToDataFrame(tradepoints, normValues, CYCLIC_INDI)

def appendPatterns(tradepoints, normValues):
    """
    Calls appendValuesToDataFrame with PATTERNS as features

    Parameters
    ----------
        tradepoints (pandas DataFrame): Contains the tradepoints extracted for a specific market
        normValues (dict): Normalized values per each feature
    """
    appendValuesToDataFrame(tradepoints, normValues, PATTERNS)

def trailPrice(lKl, hKl, tradepoints):
    """
    Recursively normalize price-related indicators using a custom MinMaxScaling function for each trail value.
    It uses higher interval klines data to get high and lower prices in the past few days to use them as reference across all indicators.

    Parameters
    ----------
        lKl (pandas DataFrame): Low interval klines information
        hKl (pandas DataFrame): High interval klines information
        tradepoints (iterable): Contains the tradepoints extracted for a specific market

    Returns
    ----------
        dict
    """
    normValues = {indi:{} for indi in TRAIL_PRICE}

    for pnt in tradepoints:
        for indi in TRAIL_PRICE:
            normValues[indi][pnt] = []
        for i in range(TRAIL_TIMES + 1):
            tpnt = pnt - i
            if tpnt > NORM_TRAILPNT_HEADROOM:
                lowPrice, highPrice = scaling.priceReference(tpnt, lKl, hKl)
                for indi in TRAIL_PRICE:
                    normValues[indi][pnt].append(scaling.MinMaxScaling(lKl[indi][tpnt], lowPrice, highPrice))
            else:
                normValues[indi][pnt].append(np.nan)
    return normValues

def trailIndexIndicators(kl, tradepoints):
    """
    Recursively normalize non zero-centered indicators using minmax_scale function for each trail value

    Parameters
    ----------
        kl (pandas DataFrame): Market's klines for base interval (the lower interval)
        tradepoints (iterable): Contains the tradepoints extracted for a specific market

    Returns
    ----------
        dict: With feature as a key and pnt's normalized value as a value
    """
    normValues = {indi:{} for indi in TRAIL_INDEX}

    for pnt in tradepoints:
        for indi in TRAIL_INDEX:
            normValues[indi][pnt] = []
        for i in range(TRAIL_TIMES + 1):
            tpnt = pnt - i
            if tpnt > NORM_TRAILPNT_HEADROOM:
                for indi in TRAIL_INDEX:
                    normValues[indi][pnt].append(minmax_scale(kl[indi][:tpnt+1])[tpnt])
            else:
                normValues[indi][pnt].append(np.nan)
    return normValues

def trailCyclicIndicators(kl, tradepoints):
    """
    Recursively normalize zero-centered indicators using maxabs_scale function for each trail value

    Parameters
    ----------
        kl (pandas DataFrame): Market's klines for base interval (the lower interval)
        tradepoints (iterable): Contains the tradepoints extracted for a specific market

    Returns
    ----------
        dict: With feature as a key and pnt's normalized value as a value
    """
    normValues = {indi:{} for indi in TRAIL_CYCLIC}

    for pnt in tradepoints:
        for indi in TRAIL_CYCLIC:
            normValues[indi][pnt] = []
        for i in range(TRAIL_TIMES + 1):
            tpnt = pnt - i
            if tpnt > NORM_TRAILPNT_HEADROOM:
                for indi in TRAIL_CYCLIC:
                    normValues[indi][pnt].append(maxabs_scale(kl[indi][:tpnt+1])[tpnt])
            else:
                normValues[indi][pnt].append(np.nan)
    return normValues

def appendTrailsToDataFrame(tradepoints, normValues, features):
    """
    Adds the amount of trailed normalized data to the corresponding tradepoints dataframe

    Parameters
    ----------
        tradepoints (pandas DataFrame): Contains the tradepoints extracted for a specific market
        normValues (dict): Normalized values per each feature
        features (dict): Features to be proccesed 
    """
    for feature, nfeatures in features.items():
        for i in range(TRAIL_TIMES + 1):
            colValues = []
            for pnt in normValues[feature]:
                colValues.append(normValues[feature][pnt][i])
            tradepoints[nfeatures + '-' + str(i)] = colValues

def appendPriceTrails(tradepoints, normValues):
    """
    Calls appendTrailsToDataFrame with TRAIL_PRICE as features

    Parameters
    ----------
        tradepoints (pandas DataFrame): Contains the tradepoints extracted for a specific market
        normValues (dict): Normalized values per each feature
     """
    appendTrailsToDataFrame(tradepoints, normValues, TRAIL_PRICE)

def appendIndexTrails(tradepoints, normValues):
    """
    Calls appendTrailsToDataFrame with TRAIL_INDEX as features

    Parameters
    ----------
        tradepoints (pandas DataFrame): Contains the tradepoints extracted for a specific market
        normValues (dict): Normalized values per each feature
    """
    appendTrailsToDataFrame(tradepoints, normValues, TRAIL_INDEX)

def appendCyclicTrails(tradepoints, normValues):
    """
    Calls appendTrailsToDataFrame with TRAIL_CYCLIC as features

    Parameters
    ----------
        tradepoints (pandas DataFrame): Contains the tradepoints extracted for a specific market
        normValues (dict): Normalized values per each feature
    """
    appendTrailsToDataFrame(tradepoints, normValues, TRAIL_CYCLIC)
