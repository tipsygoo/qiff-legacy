def rateLimits(rateLimits):
    """
    Parse exchange rate limits.

    Args:
        rateLimits (list): exchange rate limits

    Returns:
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

    Args:
        symbol (dict): symbol specific information

    Returns:
        dict
    """
    precision = {}

    precision['baseAsset'] = symbol['baseAssetPrecision']
    precision['quote'] = symbol['quotePrecision']
    precision['quoteAsset'] = symbol['quoteAssetPrecision']
    precision['baseCommission'] = symbol['baseCommissionPrecision']
    precision['quoteCommission'] = symbol['quoteCommissionPrecision']

    return precision

def functionalities(symbol):
    """
    Parse market exchange allowed functionalities.

    Args:
        symbol (dict): symbol specific information

    Returns:
        dict
    """
    functionality = {}

    functionality['icebergAllowed'] = symbol['icebergAllowed']
    functionality['ocoAllowed'] = symbol['ocoAllowed']
    functionality['quoteOrderQtyMarketAllowed'] = symbol['quoteOrderQtyMarketAllowed']
    functionality['isSpotTradingAllowed'] = symbol['isSpotTradingAllowed']
    functionality['isMarginTradingAllowed'] = symbol['isMarginTradingAllowed']

    return functionality

def filters(symbolFilters):
    """
    Parse exchange filters and create new structure to store in sniff register.

    Args:
        symbolFilters (list): Filters for a specific market

    Returns:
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
        else:
            filterDict[f['filterType']] = f
            print('New exchange filter found, ' + f['filterType'])

    return filterDict

def exchange(exchange):
    """
    Parse exchange specific information.

    Args:
        exchange (dict): exchange information

    Returns:
        dict
    """
    onlyExchange = {
        'timezone' : exchange['timezone'],
        'serverTime' : exchange['serverTime'],
        'rateLimits' : rateLimits(exchange['rateLimits'])
    }

    return onlyExchange

def symbols(exchange):
    """
    Parse exchange symbols information.

    Args:
        exchange (dict): exchange information

    Returns:
        dict
    """
    symbols = {}

    for symbol in exchange['symbols']:

        symbols[symbol['symbol']] = {
            'status' : symbol['status'],
            'precisions' : precisions(symbol),
            'orderTypes' : symbol['orderTypes'],
            'allowed' : functionalities(symbol),
            'filters' : filters(symbol['filters'])
        }

    return symbols
