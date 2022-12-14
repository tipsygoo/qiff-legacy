def stage(sniffData, increment=1):
    """
    Increment settlement order stage by increment amount.

    Parameters
    ----------
        sniffData (dict): sniff information.
        increment (int): steps to increment, default 1
    """
    sniffData['settlement_order'][-1]['stage'] += increment

def side(sniffData, side):
    """
    Update settlement order side.

    Parameters
    ----------
        sniffData (dict): sniff information.
        side (str): order side.
    """
    sniffData['settlement_order'][-1]['side'] = side

def status(sniffData, status):
    """
    Update settlement order status.

    Parameters
    ----------
        sniffData (dict): sniff information.
        status (str): order status.
    """
    sniffData['settlement_order'][-1]['status'] = status

def price(sniffData, price):
    """
    Update settlement order price.

    Parameters
    ----------
        sniffData (dict): sniff information.
        price (float): transaction price.
    """
    sniffData['settlement_order'][-1]['price'] = price

def stopPrice(sniffData, stopPrice):
    """
    Update settlement order stop price.

    Parameters
    ----------
        sniffData (dict): sniff information.
        price (float): transaction price.
    """
    sniffData['settlement_order'][-1]['stop_price'] = stopPrice

def executedQuantity(sniffData, qty):
    """
    Update settlement order quantity.

    Parameters
    ----------
        sniffData (dict): sniff information.
        qty (float): amount of assets traded.
    """
    sniffData['settlement_order'][-1]['executed_quantity'] = qty

def cummulativeQuoteQuantity(sniffData, cummQty):
    """
    Update settlement order cummulative quote quantity.

    Parameters
    ----------
        sniffData (dict): sniff information.
        cummQty (float): total amount of quote assets used for the trade.
    """
    sniffData['settlement_order'][-1]['cummulative_quote_quantity'] = cummQty

def fills(sniffData, fills):
    """
    Update settlement order fills.

    Parameters
    ----------
        sniffData (dict): sniff information.
        fills (list): information about individual transactions.
    """
    sniffData['settlement_order'][-1]['fills'] = fills

def transactionTime(sniffData, timestamp):
    """
    Update settlement order transaction time.

    Parameters
    ----------
        sniffData (dict): sniff information.
        timestamp (int): transaction timestamp (standard value converted from server).
    """
    sniffData['settlement_order'][-1]['transaction_time'] = timestamp

def updateTime(sniffData, timestamp):
    """
    Update settlment order last update time.

    Parameters
    ----------
        sniffData (dict): sniff information.
        timestamp (int): last update timestamp (standard value converted from server).

    Returns
    ----------
        float
    """
    sniffData['settlement_order'][-1]['update_time'] = timestamp

def parameters(sniffData, _type, side, status, timeIF):
    """
    Update all settlement order parameters.

    Parameters
    ----------
        sniffData (dict): sniff information.
        _type (str): order type.
        side (str): order side.
        status (str): order status.
        timeIF (str): time in force.
    """
    sniffData['settlement_order'][-1]['type'] = _type
    sniffData['settlement_order'][-1]['side'] = side
    sniffData['settlement_order'][-1]['status'] = status
    sniffData['settlement_order'][-1]['time_in_force'] = timeIF

def orderIds(sniffData, orderId, orderListId, clientOrderId):
    """
    Update all settlement order ids.

    Parameters
    ----------
        sniffData (dict): sniff information.
        orderId (int): order id given by exchange.
        orderListId (int): order list id given by exchange.
        clientOrderId (str): client order id.
    """
    sniffData['settlement_order'][-1]['order_id'] = orderId
    sniffData['settlement_order'][-1]['order_list_id'] = orderListId
    sniffData['settlement_order'][-1]['client_order_id'] = clientOrderId

def quantities(sniffData, origQty, executedQty, cummulativeQuoteQty):
    """
    Update settlement order quantities.

    Parameters
    ----------
        sniffData (dict): sniff information.
        origQty (float): amount originally traded.
        executedQty (float): total amount actually traded.
        cummulativeQuoteQty (float): total amount of quote asset.
    """
    sniffData['settlement_order'][-1]['original_quantity'] = origQty
    sniffData['settlement_order'][-1]['executed_quantity'] = executedQty
    sniffData['settlement_order'][-1]['cummulative_quote_quantity'] = cummulativeQuoteQty
