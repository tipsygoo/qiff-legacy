def stage(sniffData):
    """
    Read settlement order stage from sniff information.

    Parameters
    ----------
        sniffData (dict): sniff information.

    Returns
    ----------
        int
    """
    return sniffData['settlement_order'][-1]['stage']

def side(sniffData):
    """
    Read settlement order side from sniff information.

    Parameters
    ----------
        sniffData (dict): sniff information.

    Returns
    ----------
        str
    """
    return sniffData['settlement_order'][-1]['side']

def status(sniffData):
    """
    Read settlement order status from sniff information.

    Parameters
    ----------
        sniffData (dict): sniff information.

    Returns
    ----------
        str
    """
    return sniffData['settlement_order'][-1]['status']

def price(sniffData):
    """
    Read settlement order price.

    Parameters
    ----------
        sniffData (dict): sniff information.

    Returns
    ----------
        float
    """
    return sniffData['settlement_order'][-1]['price']

def orderType(sniffData):
    """
    Read settlement order type from sniff information.

    Parameters
    ----------
        sniffData (dict): sniff information.

    Returns
    ----------
        str
    """
    return sniffData['settlement_order'][-1]['type']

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
    return sniffData['settlement_order'][-1]['order_id']

def orderListId(sniffData):
    """
    Read order list id from sniff information.

    Parameters
    ----------
        sniffData (dict): sniff information.

    Returns
    ----------
        int
    """
    return sniffData['settlement_order'][-1]['order_list_id']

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
    return sniffData['settlement_order'][-1]['client_order_id']

def originalQuantity(sniffData):
    """
    Read settlement order original quantity.

    Parameters
    ----------
        sniffData (dict): sniff information.

    Returns
    ----------
        float
    """
    return sniffData['settlement_order'][-1]['original_quantity']

def executedQuantity(sniffData):
    """
    Read settlement order executed quantity.

    Parameters
    ----------
        sniffData (dict): sniff information.

    Returns
    ----------
        float
    """
    return sniffData['settlement_order'][-1]['executed_quantity']

def transactiontime(sniffData):
    """
    Read settlement order transaction time.

    Parameters
    ----------
        sniffData (dict): sniff information.

    Returns
    ----------
        float
    """
    return sniffData['settlement_order'][-1]['transaction_time']

def updateTime(sniffData):
    """
    Read settlement order last update time.

    Parameters
    ----------
        sniffData (dict): sniff information.

    Returns
    ----------
        float
    """
    return sniffData['settlement_order'][-1]['update_time']

def listOrderId(sniffData):
    """
    Read settlement order list id.

    Parameters
    ----------
        sniffData (dict): sniff information.

    Returns
    ----------
        int
    """
    return sniffData['settlement_order'][-1]['order_list_id']

def registers(sniffData):
    """
    Gives the total amount of settlement ordes for this trade.

    Parameters
    ----------
        sniffData (dict): sniff information.

    Returns
    ----------
        int
    """
    return len(sniffData['settlement_order'])
