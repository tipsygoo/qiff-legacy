
from trade import Trade
from utilities.helpers import Helper
from binance import Binance
from indicatorsdigest import Digest

from snifforderFunctions import SniffOrderRead

from config.config import tradeAmount, tradingFee
from config.config import profitMargin, stdProfitInc
from config.config import dynamicTrailStopMargin, stopLossMargin, dragBackMargin

from config.trade.pdt import DVG_TRADE_AMOUNT
from config.assets.pdt import DVG_QUOTE_ASSETS


class BuyOrderParams(object):

  def FixedQuantity(market, sniffData, price):

    quoteAsset = Helper.GetQuoteAsset(market)

    amount = tradeAmount[quoteAsset]

    quantity = amount / price 

    quantity = Trade.LotSizeVerification(sniffData, quantity)

    return quantity

class SellOrderParams(object):

  def ComputeThresholds(sniffData):

    price = SniffOrderRead.BuyOrderPrice(sniffData)

    target = price * (1 + profitMargin + 2 * tradingFee)
    target = Trade.ApplyPriceFilter(sniffData, target)

    stopLoss = price * (1 - stopLossMargin + 2 * tradingFee)
    stopLoss = Trade.ApplyPriceFilter(sniffData, stopLoss)

    limit = price * (1 - stopLossMargin - 8 * tradingFee)
    limit = Trade.ApplyPriceFilter(sniffData, limit)

    dragBack = stopLoss * (1 - dragBackMargin)
    dragBack = Trade.ApplyPriceFilter(sniffData, dragBack)

    return target, stopLoss, limit, dragBack

  def RecursiveTargetCalculation(sniffData, df, profit = True):

    minPriceMove = Trade.TickSizePriceFilter(sniffData)

    boughtPrice = SniffOrderRead.BuyOrderPrice(sniffData)

    marketPrice = Digest.LastPrice(df)

    profitVal = profitMargin if profit else 0

    targetPrice = boughtPrice * (1 + profitVal + 2 * tradingFee)

    profitInc = stdProfitInc

    while not Trade.ValidatePriceMove(marketPrice, targetPrice, minPriceMove):

      targetPrice = boughtPrice * (1 + (profitVal + profitInc) + 2 * tradingFee)

      profitInc += profitInc

    return Trade.ApplyPriceFilter(sniffData, targetPrice)


class TrailingParams(object):

  def Compute(sniffData, reachedTarget, basePrice, registries):

    newTarget = reachedTarget * (1 + profitMargin)
    newTarget = Trade.ApplyPriceFilter(sniffData, newTarget)

    limitPrice = reachedTarget * (1 + 2 * profitMargin)
    limitPrice = Trade.ApplyPriceFilter(sniffData, limitPrice)

    dTrailIdx = Helper.TransformRegistryForDynamicTrailIdx(registries)

    stopLimit = basePrice * (1 + dynamicTrailStopMargin[dTrailIdx])
    stopLimit = Trade.ApplyPriceFilter(sniffData, stopLimit)

    return newTarget, limitPrice, stopLimit


class SignalOrdersParams():

  def FixedQuantity(market, price):

    quoteAsset = Helper.GetQuoteAsset(market, DVG_QUOTE_ASSETS)

    amount = DVG_TRADE_AMOUNT[quoteAsset]

    quantity = amount / price 

    return quantity, amount

  def OrderBookBuy(market):

    quoteAsset = Helper.GetQuoteAsset(market, DVG_QUOTE_ASSETS)

    amount = DVG_TRADE_AMOUNT[quoteAsset]

    orderBook, submit = Binance.OrderBook(market, limit = 5)

    bookPrice = float(orderBook['asks'][0][0]) if submit else 0
    bookQty = float(orderBook['asks'][0][1]) if submit else 0

    quantity = amount / bookPrice

    return min(quantity, bookQty), amount, bookPrice

  def OrderBookSell(market, quantity):

    orderBook, submit = Binance.OrderBook(market, limit = 5)

    bookPrice = float(orderBook['bids'][0][0]) if submit else 0
    bookQty = float(orderBook['bids'][0][1]) if submit else 0

    return min(quantity, bookQty), bookPrice
