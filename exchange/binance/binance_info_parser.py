import numpy as np


def rateLimits(rateLimits):
    """
    Parse exchange rate limits.

    Parameters
    ----------
        rateLimits (list): exchange rate limits.

    Returns
    ----------
        dict
    """
    limits = {}

    for l in rateLimits:
        limits[l['rateLimitType'] + '_' + l['interval']] = {
        'interval' : l['interval'],
        'intervalNum' : l['intervalNum'],
        'limit' : l['limit']
        }

    return limits

def precisions(symbol):
    """
    Parse market exchange precisions.

    Parameters
    ----------
        symbol (dict): symbol specific information.

    Returns
    ----------
        dict
    """
    precisionsDict = {
        'baseAsset': symbol['baseAssetPrecision'],
        'quote': symbol['quotePrecision'],
        'quoteAsset': symbol['quoteAssetPrecision'],
        'baseCommission': symbol['baseCommissionPrecision'],
        'quoteCommission': symbol['quoteCommissionPrecision']
    }

    return precisionsDict

def functionalities(symbol):
    """
    Parse market exchange allowed functionalities.

    Parameters
    ----------
        symbol (dict): symbol specific information.

    Returns
    ----------
        dict
    """
    functionality = {}

    functionality['icebergAllowed'] = symbol['icebergAllowed']
    functionality['ocoAllowed'] = symbol['ocoAllowed']
    functionality['quoteOrderQtyMarketAllowed'] = symbol['quoteOrderQtyMarketAllowed']
    functionality['isSpotTradingAllowed'] = symbol['isSpotTradingAllowed']
    functionality['isMarginTradingAllowed'] = symbol['isMarginTradingAllowed']

    return functionality

def filters(symbolFilters, newfoundFilters):
    """
    Parse exchange filters and create new structure to store in sniff register.

    Parameters
    ----------
        symbolFilters (list): Filters for a specific market.
        newfoundFilters (list): list of new filters found in exchange information.

    Returns
    ----------
        dict
    """
    filterDict = {}

    for f in symbolFilters:
        if f['filterType'] == 'PRICE_FILTER':
            filterDict[f['filterType']] = {
                'minPrice' : f['minPrice'],
                'maxPrice' : f['maxPrice'],
                'tickSize' : f['tickSize']
            }
        elif f['filterType'] == 'PERCENT_PRICE':
            filterDict[f['filterType']] = {
                'multiplierUp' : f['multiplierUp'],
                'multiplierDown' : f['multiplierDown'],
                'avgPriceMins' : f['avgPriceMins']
            }
        elif f['filterType'] == 'LOT_SIZE' or f['filterType'] == 'MARKET_LOT_SIZE':
            filterDict[f['filterType']] = {
                'minQty' : f['minQty'],
                'maxQty' : f['maxQty'],
                'stepSize' : f['stepSize']
            }
        elif f['filterType'] == 'MIN_NOTIONAL':
            filterDict[f['filterType']] = {
                'minNotional' : f['minNotional'],
                'applyToMarket' : f['applyToMarket'],
                'avgPriceMins' : f['avgPriceMins']
            }
        elif f['filterType'] == 'ICEBERG_PARTS':
            filterDict[f['filterType']] = {
                'limit' : f['limit']
            }
        elif f['filterType'] == 'MAX_NUM_ORDERS':
            filterDict[f['filterType']] = {
                'maxNumOrders' : f['maxNumOrders']
            }
        elif f['filterType'] == 'MAX_NUM_ALGO_ORDERS':
            filterDict[f['filterType']] = {
                'maxNumAlgoOrders' : f['maxNumAlgoOrders']
            }
        elif f['filterType'] == 'MAX_POSITION':
            filterDict[f['filterType']] = {
                'maxPosition' : f['maxPosition']
            }
        elif f['filterType'] == 'TRAILING_DELTA':
            filterDict[f['filterType']] = {
                'minTrailingAboveDelta': f['minTrailingAboveDelta'],
                'maxTrailingAboveDelta': f['maxTrailingAboveDelta'],
                'minTrailingBelowDelta': f['minTrailingBelowDelta'],
                'maxTrailingBelowDelta': f['maxTrailingBelowDelta']
            }
        elif f['filterType'] == 'PERCENT_PRICE_BY_SIDE':
            filterDict[f['filterType']] = {
                'bidMultiplierUp': f['bidMultiplierUp'],
                'bidMultiplierDown': f['bidMultiplierDown'],
                'askMultiplierUp' : f['askMultiplierUp'],
                'askMultiplierDown': f['askMultiplierDown'],
                'avgPriceMins': f['avgPriceMins']
            }
        else:
            filterDict[f['filterType']] = f
            newfoundFilters += [f['filterType']]

    return filterDict

def exchange(exchange):
    """
    Parse exchange specific information.

    Parameters
    ----------
        exchange (dict): exchange information.

    Returns
    ----------
        dict
    """
    exchangeDict = {
        'timezone' : exchange['timezone'],
        'serverTime' : exchange['serverTime'],
        'rateLimits' : rateLimits(exchange['rateLimits'])
    }

    return exchangeDict

def symbols(exchange):
    """
    Parse exchange symbols information.

    Parameters
    ----------
        exchange (dict): exchange information.

    Returns
    ----------
        dict
    """
    newfoundFilters = []
    symbols = {}

    for symbol in exchange['symbols']:

        symbols[symbol['symbol']] = {
            'status' : symbol['status'],
            'precisions' : precisions(symbol),
            'orderTypes' : symbol['orderTypes'],
            'allowed' : functionalities(symbol),
            'filters' : filters(symbol['filters'], newfoundFilters)
        }

    if newfoundFilters:
        newfoundFilters = np.unique(newfoundFilters)
        print('New symbol filter(s) found: ', end='\n')
        for filter in newfoundFilters:
            print(filter, end='\n')

    return symbols
