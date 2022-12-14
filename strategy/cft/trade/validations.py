from common import helper

from strategy.cft.trade.params import filters
from strategy.cft.analysis import digest_klines

from strategy.cft.trade.params import compute
from strategy.cft.trade.params import verification

from controllers.sniff_controllers.sniff import sniff_api
from controllers.sniff_controllers.order import sniffdata_base_order_read
from controllers.sniff_controllers.trade import sniffdata_trade_read, sniffdata_trade_update

from config.strategy.cft.assets import QUOTE_ASSETS, BASE_ASSETS
from config.strategy.cft.assets import TRADE_AMOUNT, BASE_TRADE_AMOUNT


def tradeviability(sniff):
    """
    Analyze trade viability according to the type ('bullish' or 'berish'),
    sentiments, available balance for the asset and exchange filters.

    Update sniffdata with last market price (base price) and quantity.
    Kill sniff when trade type is bearish and base asset is not in listed for sell.

    Parameters
    ----------
        sniff (Sniff): sniff instance.
    """
    price = digest_klines.lastprice(sniff.klines)
    decimals = filters.quantitysize(sniff.data)

    orderSide = sniffdata_base_order_read.side(sniff.data)
    asset = helper.extractBaseAsset(sniff.market, QUOTE_ASSETS)
    if orderSide == 'SELL' and asset in set(BASE_ASSETS):
        freebalance = sniff.app.Wlt.freebalance(asset)
        amount = BASE_TRADE_AMOUNT[asset]
        quantity = round(amount, decimals)

        if not verification.investment(sniff, freebalance, amount, quantity, price):
            sniff.killme()

    elif orderSide == 'BUY':
        asset = helper.extractQuoteAsset(sniff.market, QUOTE_ASSETS)
        freebalance = sniff.app.Wlt.freebalance(asset)
        amount = TRADE_AMOUNT[asset]
        quantity = round(amount/price, decimals)

        if not verification.investment(sniff, freebalance, amount, quantity, price):
            sniff.killme()

    else:
        sniff.killme()

    if sniff.imAlive:
        sniffdata_trade_update.asset(sniff.data, asset)
        sniffdata_trade_update.quantity(sniff.data, quantity)
        sniffdata_trade_update.baseprice(sniff.data, price)
        sniffdata_trade_update.stage(sniff.data)
        sniff.bypassQWait()

def thresholds(sniff):
    """
    Compute and validate trade thresholds.

    Parameters
    ----------
        sniff (Sniff): sniff instance.
    """
    baseorderSide = sniffdata_base_order_read.side(sniff.data)
    baseorderPrice = sniffdata_base_order_read.price(sniff.data)

    if baseorderSide == 'BUY':
        exitMode = sniffdata_trade_read.targetExitMode(sniff.data)
        if exitMode == 'IMMEDIATE':
            target, stoploss, dragback = compute.sellthresholds(baseorderPrice)
        elif exitMode == 'TRAIL':
            trailFactor = sniffdata_trade_read.trailFactor(sniff.data)
            target, trailreset, stoploss, dragback = compute.trailthresholds(baseorderPrice, trailFactor)
            trailreset = verification.pricefilter(sniff.data, trailreset)
            sniffdata_trade_update.trailreset(sniff.data, trailreset)
    elif baseorderSide == 'SELL':
        target, stoploss, dragback = compute.buythresholds(baseorderPrice)

    target = verification.pricefilter(sniff.data, target)
    stoploss = verification.pricefilter(sniff.data, stoploss)
    dragback = verification.pricefilter(sniff.data, dragback)

    sniffdata_trade_update.target(sniff.data, target)
    sniffdata_trade_update.stoploss(sniff.data, stoploss)
    sniffdata_trade_update.dragback(sniff.data, dragback)
    sniffdata_trade_update.stage(sniff.data)

    sniff_api.write(sniff.data, sniff.market)
