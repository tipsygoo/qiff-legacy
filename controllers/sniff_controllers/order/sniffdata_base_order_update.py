def stage(sniffData, increment=1):
    """
    Increment base order stage by increment amount.

    Parameters
    ----------
        sniffData (dict): sniff information.
        increment (int): steps to increment, default 1
    """
    sniffData['base_order']['stage'] += increment

def side(sniffData, side):
    """
    Update base order side.

    Parameters
    ----------
        sniffData (dict): sniff information.
        side (str): order side.
    """
    sniffData['base_order']['side'] = side

def status(sniffData, status):
    """
    Update base order status.

    Parameters
    ----------
        sniffData (dict): sniff information.
        status (str): order status.
    """
    sniffData['base_order']['status'] = status

def price(sniffData, price):
    """
    Update base order price.

    Parameters
    ----------
        sniffData (dict): sniff information.
        price (float): transaction price.
    """
    sniffData['base_order']['price'] = price

def stopPrice(sniffData, stopPrice):
    """
    Update base order stop price.

    Parameters
    ----------
        sniffData (dict): sniff information.
        price (float): transaction price.
    """
    sniffData['base_order']['stop_price'] = stopPrice

def executedQuantity(sniffData, qty):
    """
    Update base order quantity.

    Parameters
    ----------
        sniffData (dict): sniff information.
        qty (float): amount of assets traded.
    """
    sniffData['base_order']['executed_quantity'] = qty

def cummulativeQuoteQuantity(sniffData, cummQty):
    """
    Update base order cummulative quote quantity.

    Parameters
    ----------
        sniffData (dict): sniff information.
        cummQty (float): total amount of quote assets used for the trade.
    """
    sniffData['base_order']['cummulative_quote_quantity'] = cummQty

def fills(sniffData, fills):
    """
    Update base order fills.

    Parameters
    ----------
        sniffData (dict): sniff information.
        fills (list): information about individual transactions.
    """
    sniffData['base_order']['fills'] = fills

def transactionTime(sniffData, timestamp):
    """
    Update base order transaction time.

    Parameters
    ----------
        sniffData (dict): sniff information.
        timestamp (int): transaction timestamp (standard value converted from server).
    """
    sniffData['base_order']['transaction_time'] = timestamp

def updateTime(sniffData, timestamp):
    """
    Update base order last update time.

    Parameters
    ----------
        sniffData (dict): sniff information.
        timestamp (int): last update timestamp (standard value converted from server).

    Returns
    ----------
        float
    """
    sniffData['base_order']['update_time'] = timestamp

def parameters(sniffData, _type, side, status, timeIF):
    """
    Update all base order parameters.

    Parameters
    ----------
        sniffData (dict): sniff information.
        _type (str): order type.
        side (str): order side.
        status (str): order status.
        timeIF (str): time in force.
    """
    sniffData['base_order']['type'] = _type
    sniffData['base_order']['side'] = side
    sniffData['base_order']['status'] = status
    sniffData['base_order']['time_in_force'] = timeIF

def orderIds(sniffData, orderId, orderListId, clientOrderId):
    """
    Update all base order ids.

    Parameters
    ----------
        sniffData (dict): sniff information.
        orderId (int): order id given by exchange.
        orderListId (int): order list id given by exchange.
        clientOrderId (str): client order id.
    """
    sniffData['base_order']['order_id'] = orderId
    sniffData['base_order']['order_list_id'] = orderListId
    sniffData['base_order']['client_order_id'] = clientOrderId

def quantities(sniffData, origQty, executedQty, cummulativeQuoteQty):
    """
    Update base order quantities.

    Parameters
    ----------
        sniffData (dict): sniff information.
        origQty (float): amount originally traded.
        executedQty (float): total amount actually traded.
        cummulativeQuoteQty (float): total amount of quote asset.
    """
    sniffData['base_order']['original_quantity'] = origQty
    sniffData['base_order']['executed_quantity'] = executedQty
    sniffData['base_order']['cummulative_quote_quantity'] = cummulativeQuoteQty
