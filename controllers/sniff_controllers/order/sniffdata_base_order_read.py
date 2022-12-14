def stage(sniffData):
    """
    Read base order stage from sniff information.

    Parameters
    ----------
        sniffData (dict): sniff information.

    Returns
    ----------
        int
    """
    return sniffData['base_order']['stage']

def side(sniffData):
    """
    Read base order side from sniff information.

    Parameters
    ----------
        sniffData (dict): sniff information.

    Returns
    ----------
        str
    """
    return sniffData['base_order']['side']

def status(sniffData):
    """
    Read base order status from sniff information.

    Parameters
    ----------
        sniffData (dict): sniff information.

    Returns
    ----------
        str
    """
    return sniffData['base_order']['status']

def price(sniffData):
    """
    Read base order price.

    Parameters
    ----------
        sniffData (dict): sniff information.

    Returns
    ----------
        float
    """
    return sniffData['base_order']['price']

def orderType(sniffData):
    """
    Read base order type from sniff information.

    Parameters
    ----------
        sniffData (dict): sniff information.

    Returns
    ----------
        str
    """
    return sniffData['base_order']['type']

def orderId(sniffData):
    """
    Read order id from sniff information.

    Parameters
    ----------
        sniffData (dict): sniff information.

    Returns
    ----------
        int
    """
    return sniffData['base_order']['order_id']

def clientOrderId(sniffData):
    """
    Read order id from sniff information.

    Parameters
    ----------
        sniffData (dict): sniff information.

    Returns
    ----------
        str
    """
    return sniffData['base_order']['client_order_id']

def executedQuantity(sniffData):
    """
    Read base order executed quantity.

    Parameters
    ----------
        sniffData (dict): sniff information.

    Returns
    ----------
        float
    """
    return sniffData['base_order']['executed_quantity']

def cummulativeQuoteQuantity(sniffData):
    """
    Read base order cummulative quote quantity.

    Parameters
    ----------
        sniffData (dict): sniff information.

    Returns
    ----------
        float
    """
    return sniffData['base_order']['cummulative_quote_quantity']

def transactionTime(sniffData):
    """
    Read base order transaction time.

    Parameters
    ----------
        sniffData (dict): sniff information.

    Returns
    ----------
        float
    """
    return sniffData['base_order']['transaction_time']

def updateTime(sniffData):
    """
    Read base order last update time.

    Parameters
    ----------
        sniffData (dict): sniff information.

    Returns
    ----------
        float
    """
    return sniffData['base_order']['update_time']
