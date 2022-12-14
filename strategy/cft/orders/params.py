from common import helper

from strategy.cft.trade.params import filters
from strategy.cft.analysis import digest_klines

from controllers.sniff_controllers.trade import sniffdata_trade_read
from controllers.sniff_controllers.order import sniffdata_base_order_read
from controllers.sniff_controllers.order import sniffdata_settlement_order_read


def settlementQuantityTarget(sniff):    
    """
    Verify order target and quantity.

    Sell order quantity should be verified in case ticker size has been updated in the exchange.
    Buy order quantity should be verified, as it is computed needs to be truncated to avoid setting
    a value which will requiere more of the available amount for this trade.

    Target is choosen to optimize trade gains. (Useful for market orders or wait_limit orders)

    Parameters
    ----------
        sniff (Sniff): sniff instance.

    Returns
    ----------
        (float, float)
    """
    side = sniffdata_settlement_order_read.side(sniff.data)

    decimals = filters.quantitysize(sniff.data)
    tradeTarget = sniffdata_trade_read.target(sniff.data)

    lastPrice = digest_klines.lastprice(sniff.klines)
    bestTarget = min(lastPrice, tradeTarget) if side == 'BUY' else max(lastPrice, tradeTarget)

    if side == 'SELL':
        quantity = sniffdata_base_order_read.executedQuantity(sniff.data)
        verifiedQty = helper.truncate(quantity, decimals)
    elif side == 'BUY':
        quoteQty = sniffdata_base_order_read.cummulativeQuoteQuantity(sniff.data)
        verifiedQty = helper.truncate(quoteQty / bestTarget, decimals)

    return (verifiedQty, bestTarget)
