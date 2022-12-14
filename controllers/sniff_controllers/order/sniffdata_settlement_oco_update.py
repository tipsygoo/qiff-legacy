def listparams(sniffData, listId, contingency, statusType, orderStatus, listClientId, timestamp):
    """
    Update list order params.

    Parameters
    ----------
        sniffData (dict): sniff information.
        listId (int): list order id.
        contingency (str): contingency type.
        statusType (str): list order status type.
        orderStatus (str): list order status.
        listClientId (str): list order client id.
        timestamp (int): transaction timestamp.
    """
    sniffData['settlement_order'][-1]['order_list_id'] = listId
    sniffData['settlement_order'][-1]['contingency_type'] = contingency
    sniffData['settlement_order'][-1]['list_status_type'] = statusType
    sniffData['settlement_order'][-1]['list_order_status'] = orderStatus
    sniffData['settlement_order'][-1]['list_client_order_id'] = listClientId
    sniffData['settlement_order'][-1]['tansaction_time'] = timestamp

def orderParams(sniffData, idx, _type, side, status, timeIF):
    """
    Update settlement order report parameters.

    Parameters
    ----------
        sniffData (dict): sniff information.
        idx (int): corresponding index of the order to update.
        _type (str): order type.
        side (str): order side.
        status (str): order status.
        timeIF (str): time in force.
    """
    sniffData['settlement_order'][-1]['order_reports'][idx]['type'] = _type
    sniffData['settlement_order'][-1]['order_reports'][idx]['side'] = side
    sniffData['settlement_order'][-1]['order_reports'][idx]['status'] = status
    sniffData['settlement_order'][-1]['order_reports'][idx]['time_in_force'] = timeIF

def orderIds(sniffData, idx, orderId, orderListId, clientOrderId):
    """
    Update settlement order report ids.

    Parameters
    ----------
        sniffData (dict): sniff information.
        idx (int): corresponding index of the order to update.
        orderId (int): order id given by exchange.
        orderListId (int): order list id given by exchange.
        clientOrderId (str): client order id.
    """
    sniffData['settlement_order'][-1]['order_reports'][idx]['order_id'] = orderId
    sniffData['settlement_order'][-1]['order_reports'][idx]['order_list_id'] = orderListId
    sniffData['settlement_order'][-1]['order_reports'][idx]['client_order_id'] = clientOrderId

def orderQuantities(sniffData, idx, origQty, executedQty, cummulativeQuoteQty):
    """
    Update settlement order report quantities.

    Parameters
    ----------
        sniffData (dict): sniff information.
        idx (int): corresponding index of the order to update.
        origQty (float): amount originally traded.
        executedQty (float): total amount actually traded.
        cummulativeQuoteQty (float): total amount of quote asset.
    """
    sniffData['settlement_order'][-1]['order_reports'][idx]['original_quantity'] = origQty
    sniffData['settlement_order'][-1]['order_reports'][idx]['executed_quantity'] = executedQty
    sniffData['settlement_order'][-1]['order_reports'][idx]['cummulative_quote_quantity'] = cummulativeQuoteQty

def orderExecutedQuantity(sniffData, idx, quantity):
    """
    Update settlement order report price.

    Parameters
    ----------
        sniffData (dict): sniff information.
        idx (int): corresponding index of the order to update.
        quantity (float): executed quantity.
    """    
    sniffData['settlement_order'][-1]['order_reports'][idx]['executed_quantity'] = quantity

def orderCummQuoteQuantity(sniffData, idx, quantity):
    """
    Update settlement order report price.

    Parameters
    ----------
        sniffData (dict): sniff information.
        idx (int): corresponding index of the order to update.
        quantity (float): cummulative quote quantity quantity.
    """    
    sniffData['settlement_order'][-1]['order_reports'][idx]['cummulative_quote_quantity'] = quantity

def orderPrice(sniffData, idx, price):
    """
    Update settlement order report price.

    Parameters
    ----------
        sniffData (dict): sniff information.
        idx (int): corresponding index of the order to update.
        price (float): transaction price.
    """
    sniffData['settlement_order'][-1]['order_reports'][idx]['price'] = price

def orderStopPrice(sniffData, idx, price):
    """
    Update settlement order report price.

    Parameters
    ----------
        sniffData (dict): sniff information.
        idx (int): corresponding index of the order to update.
        price (float): stop loss price.
    """
    sniffData['settlement_order'][-1]['order_reports'][idx]['stop_price'] = price

def orderTransactionTime(sniffData, idx, timestamp):
    """
    Update settlement order transaction time.

    Parameters
    ----------
        sniffData (dict): sniff information.
        idx (int): corresponding index of the order to update.
        timestamp (int): transaction timestamp (standard value converted from server).
    """
    sniffData['settlement_order'][-1]['order_reports'][idx]['transaction_time'] = timestamp

def orderUpdateTime(sniffData, idx, timestamp):
    """
    Update settlement order updated time.

    Parameters
    ----------
        sniffData (dict): sniff information.
        idx (int): corresponding index of the order to update.
        timestamp (int): transaction timestamp (standard value converted from server).
    """
    sniffData['settlement_order'][-1]['order_reports'][idx]['update_time'] = timestamp

def orderStatus(sniffData, idx, status):
    """
    Update settlement order report status.

    Parameters
    ----------
        sniffData (dict): sniff information.
        idx (int): corresponding index of the order to update.
        status (str): current order status.
    """
    sniffData['settlement_order'][-1]['order_reports'][idx]['status'] = status

def listStatusType(sniffData, status):
    """
    Update list status type.

    Parameters
    ----------
        sniffData (dict): sniff information.
        status (str): list status type.    
    """
    sniffData['settlement_order'][-1]['list_status_type'] = status

def listOrderStatus(sniffData, status):
    """
    Update list order status.

    Parameters
    ----------
        sniffData (dict): sniff information.
        status (str): list status type.    
    """
    sniffData['settlement_order'][-1]['list_order_status'] = status
