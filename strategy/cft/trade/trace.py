from datetime import datetime as dt

from common import formatting

from strategy.cft.analysis import digest_klines
from strategy.cft.trade.params import compute, verification

from controllers.sniff_controllers.trade import sniffdata_trade_read
from controllers.sniff_controllers.order import sniffdata_base_order_read, sniffdata_settlement_oco_read
from controllers.sniff_controllers.order import sniffdata_settlement_order_update, sniffdata_settlement_order_read

from config.strategy.cft.scheme import TRADE_EXPIRES, EXPIRATION_TH
from config.strategy.cft.scheme import STOPLOSS_EXIT_MODE, DRAGBACK_EXIT_MODE


def profitString(sniff, price, side):
    """
    Print current formatted profit string.

    Parameters
    ----------
        sniff (Sniff): sniff instance.
        price (float): last price.
        side (str): settlement order side.

    Returns
    ----------
        datetime.timedelta
    """
    basePrice = sniffdata_base_order_read.price(sniff.data)
    basetime = sniffdata_base_order_read.transactionTime(sniff.data)
    elapsedtime = dt.now() - dt.fromtimestamp(basetime)

    profit = ((price/basePrice) - 1) * 100 if side == 'SELL' else ((price/basePrice) - 1) * -100
    profitstring = formatting.profitcolor(round(profit, 2))

    print(f'{sniff.sniffer_p.name} {sniff.sniffer_p.pid} @tracing {profitstring} {elapsedtime.days}d')

    return elapsedtime

def trace(sniff):
    """

    Paremeters
    ----------
        sniff (Sniff): sniff instance.
    """
    currentPrice = digest_klines.lastprice(sniff.klines)

    listId = sniffdata_settlement_order_read.orderListId(sniff.data)
    if listId != -1:
        side = sniffdata_settlement_oco_read.orderSide(sniff.data, 0)
    else:
        side = sniffdata_settlement_order_read.side(sniff.data)

    exitMode = sniffdata_trade_read.targetExitMode(sniff.data)
    target, stoploss, dragback, trailreset = sniffdata_trade_read.thresholds(sniff.data)

    elapsedtime = profitString(sniff, currentPrice, side)

    # Target
    if (side == 'SELL' and currentPrice >= target) or (side == 'BUY' and currentPrice <= target):
        sniff.data['trade']['query'] = 1  # LIMIT_MAKER

        sniffdata_settlement_order_update.stage(sniff.data)
        sniff.bypassQWait()

    # Trail stoploss 
    elif listId != -1 and currentPrice < trailreset:
        stopLossLimit = sniffdata_settlement_oco_read.orderPrice(sniff.data, 0)
        if currentPrice <= stopLossLimit:
            sniff.data['trade']['query'] = 0 # STOP_LOSS_LIMIT

            sniffdata_settlement_order_update.stage(sniff.data)
            sniff.bypassQWait()

    # Trail reset
    elif side == 'SELL' and exitMode == 'TRAIL' and currentPrice >= trailreset:
        factor = sniffdata_trade_read.trailFactor(sniff.data)
        stoplimit, trailreset = compute.trailreset(currentPrice, trailreset, factor)
        sniff.data['trade']['reset'] = {
            'order_type': 'OCO',
            'trailreset': verification.pricefilter(sniff.data, trailreset),
            'stoplimit': verification.pricefilter(sniff.data, stoplimit),
        }
        sniffdata_settlement_order_update.stage(sniff.data, increment=2)
        sniff.bypassQWait()

    # Stoploss
    elif (side == 'SELL' and dragback < currentPrice < stoploss) or (side == 'BUY' and dragback > currentPrice > stoploss):
        if STOPLOSS_EXIT_MODE == 'WHEN_EXPIRE' and TRADE_EXPIRES and int(elapsedtime.total_seconds()/3600) >= EXPIRATION_TH:
            sniff.data['trade']['reset'] = {
                'order_type': 'MARKET'
            }
            sniffdata_settlement_order_update.stage(sniff.data, increment=2)
            sniff.bypassQWait()
        elif STOPLOSS_EXIT_MODE == 'IMMEDIATE_LIMIT':
            sniff.data['trade']['reset'] = {
                'order_type': 'LIMIT',
                'limit': stoploss
            }
            sniffdata_settlement_order_update.stage(sniff.data, increment=2)
            sniff.bypassQWait()

    # Dragback
    elif (side == 'SELL' and currentPrice <= dragback) or (side == 'BUY' and currentPrice >= dragback):
        if (DRAGBACK_EXIT_MODE == 'STAKE_WHEN_EXPIRE' and TRADE_EXPIRES and int(elapsedtime.total_seconds()/3600) >= EXPIRATION_TH) or DRAGBACK_EXIT_MODE == 'STAKE_IMMEDIATELY':
            # TO DO
            # Stake process
            pass
        elif DRAGBACK_EXIT_MODE == 'LIQUIDATE':
            sniff.data['trade']['reset'] = {
                'order_type': 'MARKET'
            }
            sniffdata_settlement_order_update.stage(sniff.data, increment=2)
            sniff.bypassQWait()
