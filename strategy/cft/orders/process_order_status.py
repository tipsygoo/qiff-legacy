from controllers.sniff_controllers.order import sniffdata_base_order_read, sniffdata_base_order_update
from controllers.sniff_controllers.order import sniffdata_settlement_order_read, sniffdata_settlement_order_update

from config.strategy.cft.stages import BASE_ORDER_STAGE, SETTLEMENT_ORDER_STAGE


def baseOrderStatus(sniffData, status):
    """
    Increment base order stage according to current order status.

    Parameters
    ----------
        sniffData (dict): sniff information.
        status (str): current order status.
    """
    stage = sniffdata_base_order_read.stage(sniffData)

    if status == 'NEW' or status == 'PARTIALLY_FILLED':
        if BASE_ORDER_STAGE[stage] == 'SET_ORDER':
            sniffdata_base_order_update.stage(sniffData)

    elif status == 'FILLED':
        if BASE_ORDER_STAGE[stage] == 'QUERY_ORDER':
            sniffdata_base_order_update.stage(sniffData)
        elif BASE_ORDER_STAGE[stage] == 'SET_ORDER':
            sniffdata_base_order_update.stage(sniffData, increment=2)

    else:
        if BASE_ORDER_STAGE[stage] == 'SET_ORDER':
            sniffdata_base_order_update.stage(sniffData, increment=3)

def settlementOrderStatus(sniffData, status):
    """
    Increment settlement order stage according to current order status.

    Parameters
    ----------
        sniffData (dict): sniff information.
        status (str): current order status.
    """
    stage = sniffdata_settlement_order_read.stage(sniffData)

    if status == 'NEW' or status == 'PARTIALLY_FILLED':
        if SETTLEMENT_ORDER_STAGE[stage] == 'SETTLEMENT_ORDER':
            sniffdata_settlement_order_update.stage(sniffData) # TRACE (1)
        elif SETTLEMENT_ORDER_STAGE[stage] == 'QUERY_ORDER':
            sniffdata_settlement_order_update.stage(sniffData, increment=-1)

    elif status == 'FILLED':
        if SETTLEMENT_ORDER_STAGE[stage] == 'SETTLEMENT_ORDER':
            sniffdata_settlement_order_update.stage(sniffData, increment=4) # FILLED (4)
        elif SETTLEMENT_ORDER_STAGE[stage] == 'QUERY_ORDER':
            sniffdata_settlement_order_update.stage(sniffData, increment=2)
        elif SETTLEMENT_ORDER_STAGE[stage] == 'CANCEL_ORDER':
            sniffdata_settlement_order_update.stage(sniffData)

    elif status == 'CANCELED':
        if SETTLEMENT_ORDER_STAGE[stage] == 'QUERY_ORDER':
            sniffdata_settlement_order_update.stage(sniffData, increment=-2) # SETTLEMENT_ORDER (0)
        elif SETTLEMENT_ORDER_STAGE[stage] == 'CANCEL_ORDER':
            sniffdata_settlement_order_update.stage(sniffData, increment=-3) 

    else:
        if SETTLEMENT_ORDER_STAGE[stage] == 'SETTLEMENT_ORDER':
            sniffdata_settlement_order_update.stage(sniffData, increment=5) # REJECTED/EXPIRED (5)
        elif SETTLEMENT_ORDER_STAGE[stage] == 'QUERY_ORDER':
            sniffdata_settlement_order_update.stage(sniffData, increment=3)
        elif SETTLEMENT_ORDER_STAGE[stage] == 'CANCEL_ORDER':
            sniffdata_settlement_order_update.stage(sniffData, increment=2)
