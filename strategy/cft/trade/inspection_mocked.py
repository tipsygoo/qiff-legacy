from controllers.sniff_controllers.trade import sniffdata_trade_read
from controllers.sniff_controllers.order import sniffdata_base_order_read
from controllers.sniff_controllers.order import sniffdata_settlement_order_read

from strategy.cft.trade.trace import trace
from strategy.cft.trade.finalize import wrapup, pending
from strategy.cft.trade.validations import tradeviability, thresholds

from strategy.cft.analysis.oracle import prognosticator

from strategy.cft.orders.base_order_mocked import baseorder, baseorderQuery
from strategy.cft.orders.settlement_order_mocked import settlementOrder, settlementQuery, settlementCancel

from controllers.sniff_controllers.trade.sniffdata_trade_update import stage as tradestage

from config.strategy.cft.stages import TRADE_STAGE
from config.strategy.cft.stages import BASE_ORDER_STAGE, SETTLEMENT_ORDER_STAGE


def tradeInspection(sniff):
    """
    Inspect trade's stage and route to corresponding steps.

    Parameters
    ----------
        sniff (Sniff): sniff instance.
    """
    sniff.setQWait()
    stage = sniffdata_trade_read.stage(sniff.data)

    if TRADE_STAGE[stage] == 'FORCASTING':
        prognosticator(sniff)
    elif TRADE_STAGE[stage] == 'PREDICTED':
        tradeviability(sniff)
    elif TRADE_STAGE[stage] == 'VERIFIED':
        baseInspection(sniff)
    elif TRADE_STAGE[stage] == 'INITIATED':
        thresholds(sniff)
    elif TRADE_STAGE[stage] == 'TRACING':
        settlementInspection(sniff)

def baseInspection(sniff):
    """
    Inspect base order's stage and route to corresponing steps.

    Parameters
    ----------
        sniff (Sniff): sniff instance.
    """
    stage = sniffdata_base_order_read.stage(sniff.data)

    if BASE_ORDER_STAGE[stage] == 'SET_ORDER':
        baseorder(sniff)
    elif BASE_ORDER_STAGE[stage] == 'QUERY_ORDER':
        baseorderQuery(sniff)
    elif BASE_ORDER_STAGE[stage] == 'FILLED':
        tradestage(sniff.data)
    elif BASE_ORDER_STAGE[stage] == 'REJECTED/EXPIRED':
        sniff.killme()

def settlementInspection(sniff):
    """
    Inspect settlement order's stage and route to corresponing steps.

    Parameters
    ----------
        sniff (Sniff): sniff instance.
    """
    stage = sniffdata_settlement_order_read.stage(sniff.data)
    listOrderId = sniffdata_settlement_order_read.listOrderId(sniff.data)

    if SETTLEMENT_ORDER_STAGE[stage] == 'SETTLEMENT_ORDER':
        settlementOrder(sniff)
    elif SETTLEMENT_ORDER_STAGE[stage] == 'TRACE':
        trace(sniff)
    elif SETTLEMENT_ORDER_STAGE[stage] == 'QUERY_ORDER' and listOrderId == -1:
        settlementQuery(sniff, 'FILLED')
    elif SETTLEMENT_ORDER_STAGE[stage] == 'QUERY_ORDER' and listOrderId != -1:
        settlementQuery(sniff, 'ALL_DONE')
    elif SETTLEMENT_ORDER_STAGE[stage] == 'CANCEL_ORDER':
        settlementCancel(sniff)
    elif SETTLEMENT_ORDER_STAGE[stage] == 'FILLED':
        wrapup(sniff)
    elif SETTLEMENT_ORDER_STAGE[stage] == 'REJECTED/EXPIRED':
        pending(sniff)
