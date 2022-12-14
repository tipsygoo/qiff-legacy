def listOrderId(sniffData):
    """
    Read settlement list order id from sniff information.

    Parameters
    ----------
        sniffData (dict): sniff information.

    Returns
    ----------
        int
    """
    return sniffData['settlement_order'][-1]['order_list_id']

def listClientOrderId(sniffData):
    """
    Read settlement list client order id from sniff information.

    Parameters
    ----------
        sniffData (dict): sniff information.

    Returns
    ----------
        str
    """
    return sniffData['settlement_order'][-1]['list_client_order_id']

def listOrderStatus(sniffData):
    """
    Read settlement list order status from sniff information.

    Parameters
    ----------
        sniffData (dict): sniff information.

    Returns
    ----------
        str
    """
    return sniffData['settlement_order'][-1]['list_order_status']

def orderStatus(sniffData, idx):
    """
    Read order report status.

    Parameters
    ----------
        sniffData (dict): sniff information.
        idx (int): order index.

    Returns
    ----------
        str
    """
    return sniffData['settlement_order'][-1]['order_reports'][idx]['status']

def orderSide(sniffData, idx):
    """
    Read order report side.

    Parameters
    ----------
        sniffData (dict): sniff information.
        idx (int): order index.

    Returns
    ----------
        str
    """
    return sniffData['settlement_order'][-1]['order_reports'][idx]['side']

def orderOriginalQuantity(sniffData, idx):
    """
    Read order report original quantity.

    Parameters
    ----------
        sniffData (dict): sniff information.
        idx (int): order index.

    Returns
    ----------
        float
    """
    return sniffData['settlement_order'][-1]['order_reports'][idx]['original_quantity']

def orderExecutedQuantity(sniffData, idx):
    """
    Read order report executed quantity.

    Parameters
    ----------
        sniffData (dict): sniff information.
        idx (int): order index.

    Returns
    ----------
        float
    """
    return sniffData['settlement_order'][-1]['order_reports'][idx]['executed_quantity']

def orderPrice(sniffData, idx):
    """
    Read order report price.

    Parameters
    ----------
        sniffData (dict): sniff information.
        idx (int): corresponding index of the order to update.

    Returns
    ----------
        float
    """
    return sniffData['settlement_order'][-1]['order_reports'][idx]['price']

def orderStopPrice(sniffData, idx):
    """
    Read order report stop price.

    Parameters
    ----------
        sniffData (dict): sniff information.
        idx (int): corresponding index of the order to update.

    Returns
    ----------
        float
    """
    return sniffData['settlement_order'][-1]['order_reports'][idx]['stop_price']

def orderId(sniffData, idx):
    """
    Read order report order id.

    Parameters
    ----------
        sniffData (dict): sniff information.
        idx (int): corresponding index of the order to update.

    Returns
    ----------
        int
    """
    return sniffData['settlement_order'][-1]['order_reports'][idx]['order_id']

def orderClientId(sniffData, idx):
    """
    Read order report client order id.

    Parameters
    ----------
        sniffData (dict): sniff information.
        idx (int): corresponding index of the order to update.

    Returns
    ----------
        str
    """
    return sniffData['settlement_order'][-1]['order_reports'][idx]['client_order_id']

def orderListId(sniffData, idx):
    """
    Read order report list order id.

    Parameters
    ----------
        sniffData (dict): sniff information.
        idx (int): corresponding index of the order to update.

    Returns
    ----------
        int
    """
    return sniffData['settlement_order'][-1]['order_reports'][idx]['order_list_id']

def orderType(sniffData, idx):
    """
    Read order report type.

    Parameters
    ----------
        sniffData (dict): sniff information.
        idx (int): corresponding index of the order to update.

    Returns
    ----------
        str
    """
    return sniffData['settlement_order'][-1]['order_reports'][idx]['type']

def orderUpdateTime(sniffData, idx):
    """
    Read order update time.

    Parameters
    ----------
        sniffData (dict): sniff information.
        idx (int): corresponding index of the order to update.

    Returns
    ----------
        int
    """
    return sniffData['settlement_order'][-1]['order_reports'][idx]['update_time']

def status(sniffData):
    """
    Analyze general OCO order status.

    It returns a the status of a normal order instead of returning the
    list order status of the oco order.

    Parameters
    ----------
        sniffData (dict): sniff information.

    Returns
    ----------
        str
    """
    listStatus = sniffData['settlement_order'][-1]['list_order_status']
    limitStatus = sniffData['settlement_order'][-1]['order_reports'][1]['status']
    stoplossStatus = sniffData['settlement_order'][-1]['order_reports'][0]['status']

    if limitStatus == stoplossStatus:
        return limitStatus

    if listStatus == 'EXECUTING':
        if limitStatus == 'NEW' or stoplossStatus == 'NEW':
            return 'NEW'
        elif limitStatus == 'PARTIALLY_FILLED' or stoplossStatus == 'PARTIALLY_FILLED':
            return 'PARTIALLY_FILLED'

    if listStatus == 'ALL_DONE':
        if limitStatus == 'FILLED' or stoplossStatus == 'FILLED':
            return 'FILLED'
        elif limitStatus == 'CANCELED' or stoplossStatus == 'CANCELED':
            return 'CANCELED'

    return 'EXPIRED'
