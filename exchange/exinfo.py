def marketFilters(market, exSymbols):
    """
    Extract filters from exchange data for a specific market.

    Parameters
    ----------
        market (str): market name.
        exSymbols (dict): listed symbols in exchange with complete information.

    Returns
    ----------
        dict
    """
    filters = exSymbols[market]['filters']

    return filters

def marketPrecision(market, exSymbols):
    """
    Extract precisions from exchange data for a specific market.

    Parameters
    ----------
        market (str): market name.
        exSymbols (dict): listed symbols in exchange with complete information.

    Returns
    ----------
        dict
    """
    precisions = exSymbols[market]['precisions']

    return precisions
