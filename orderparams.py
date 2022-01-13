
from trade import Trade
from binance import Market
from helpers import Helper
from digestindicators import Digest

from snifforderFunctions import SniffOrderRead

from config import tradeAmount, tradingFee
from config import profitMargin, stdProfitInc
from config import dynamicTrailStopMargin, stopLossMargin, dragBackMargin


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

    stopLimit = basePrice * (1 + dynamicTrailStopMargin[Helper.ReSizeSellRegistries(registries)])
    stopLimit = Trade.ApplyPriceFilter(sniffData, stopLimit)

    return newTarget, limitPrice, stopLimit

