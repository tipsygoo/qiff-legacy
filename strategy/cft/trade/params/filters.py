import math

from controllers.sniff_controllers.exchange import sniffdata_exchange_read


def quantitysize(sniffData):
    """
    Extract max number of decimals allowed for quantity value.

    Extract step size from LOT_SIZE, then compute the inverse step to get the number
    of decimals allowed for quantity values.

    Parameters
    ----------
        sniffData (dict): sniff's information.

    Returns
    ---------
        int
    """
    Lot_Size = sniffdata_exchange_read.filters(sniffData, 'LOT_SIZE')
    stepSize = float(Lot_Size['stepSize'])
    invStep = str(math.ceil(1/stepSize))
    decimals = len(invStep) - 1

    return int(decimals)

def pricesize(sniffData):
    """
    Extract max number of decimals allowed for price value.

    Parameters
    ----------
        sniffData (dict): sniff's information.

    Returns
    ---------
        int
    """
    Price_Filter = sniffdata_exchange_read.filters(sniffData, 'PRICE_FILTER')
    minPrice = float(Price_Filter['minPrice'])
    invMinPrice = str(int(1/minPrice))
    decimals = len(invMinPrice) - 1

    return int(decimals)

def minpricemove(sniffData):
    """
    Extract minimum price move from price filter.

    Parameters
    ----------
        sniffData (dict): sniff's information.

    Returns
    ---------
        float
    """
    Price_Filter = sniffdata_exchange_read.filters(sniffData, 'PRICE_FILTER')
    tickSize = float(Price_Filter['tickSize'])

    return tickSize

def tradesize(sniffData):
    """
    Extract trade amount from exchange filter definition.

    Parameters
    ----------
        sniffData (dict): sniff's information.

    Returns
    ---------
        float
    """
    Lot_Size = sniffdata_exchange_read.filters(sniffData, 'LOT_SIZE')
    minQty = float(Lot_Size['minQty'])

    return minQty

def ordersize(sniffData):
    """
    Extract order size from exchange filter definition.

    Parameters
    ----------
        sniffData (dict): sniff's information.

    Returns
    ---------
        float
    """
    Min_Notional = sniffdata_exchange_read.filters(sniffData, 'MIN_NOTIONAL')
    minNotional = float(Min_Notional['minNotional'])

    return minNotional
