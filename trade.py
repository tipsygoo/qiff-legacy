import math

from notify import Notify

from klines import GetValue

from common.helpers import Helper, Stamp

from filesystem.interface import removeFile
from strategy.record_relocation import relocateFile

from sniffFunctions import Sniff
from snifforderFunctions import SniffOrderRead
from sniffexchangeFunctions import SniffExchangeRead
from snifftradeFunctions import SniffTradeUpdate, SniffTradeRead

from config.exchange.binance import TRADING_FEE

from config.cft.directories import ACTIVE_SNIFF_PATH, WRAPPED_SNIFF_PATH


class Trade(object):

  def BuySellStatus(sniffData):

    buyStatus = SniffOrderRead.BuyOrderStatus(sniffData)

    sellStatus = SniffOrderRead.SellOrderStatus(sniffData)

    return buyStatus, sellStatus

  def ApplyPriceFilter(sniffData, price):

    PRICE_FILTER = SniffExchangeRead.Filters(sniffData, 'PRICE_FILTER')

    minPrice = float(PRICE_FILTER['minPrice'])

    ref = str(int(1/minPrice))

    decimals = len(ref) - 1

    return round(price, decimals)

  def TickSizePriceFilter(sniffData):

    PRICE_FILTER = SniffExchangeRead.Filters(sniffData, 'PRICE_FILTER')

    tickSize = float(PRICE_FILTER['tickSize'])

    return tickSize

  def LotSizeVerification(sniffData, quantity):

    LOT_SIZE = SniffExchangeRead.Filters(sniffData, 'LOT_SIZE')

    stepSize = float(LOT_SIZE['stepSize'])

    inverseStep = str(math.ceil(1/stepSize))

    decimals = len(inverseStep) - 1

    ##
    # Truncate quantity for open orders in case LOT_SIZE is updated by the Exchange
    ##

    if SniffTradeRead.Status(sniffData) < 2:

      return round(quantity, decimals)

    else:

      return Helper.Truncate(quantity, decimals)

  def FilterValidation(sniffData, quantity, price):

    # ICEBERG_PARTS = SniffExchangeRead.Filters(sniffData, 'ICEBERG_PARTS')

    # limit = float(ICEBERG_PARTS['limit'])

    LOT_SIZE = SniffExchangeRead.Filters(sniffData, 'LOT_SIZE')

    MIN_NOTIONAL = SniffExchangeRead.Filters(sniffData, 'MIN_NOTIONAL')

    minQty = float(LOT_SIZE['minQty'])

    minNotional = float(MIN_NOTIONAL['minNotional'])

    investment = price * quantity

    if quantity >= minQty and investment >= minNotional:

      return 'Conditions Met', True

    else:

      if quantity < minQty and investment < minNotional:

        return 'Trade Amount & Order Size', False 

      elif quantity < minQty:

        return 'Trade Amount', False

      elif investment < minNotional:

        return 'Order Size', False

      else:

        return 'Unknown', False

  def ValidatePriceMove(marketPrice, targetPrice, minPriceMove):  

    diff = targetPrice - marketPrice

    return True if diff >= minPriceMove else False  

  def ComputeProfitReference(sniffData):

    boughtPrice = SniffOrderRead.BuyOrderPrice(sniffData)

    profitReference =  round(boughtPrice * (1 + 2 * TRADING_FEE), 8)

    return profitReference

  def GetSellPrice(sniffData):

    sellOrderType = SniffOrderRead.SellOrderType(sniffData)

    if sellOrderType == 'OCO':

      lmtQty = SniffOrderRead.SellOrderLimitExeQty(sniffData)

      sellPrice = SniffOrderRead.SellOrderPrice(sniffData) if lmtQty > 0 else SniffOrderRead.SellOrderLimitLossPrice(sniffData)

    else: 

      sellPrice = SniffOrderRead.SellOrderPrice(sniffData)

    return sellPrice

  def DurationString(sniffData):

    ##
    # Time when buy order was placed (executed)
    ##
    tradeStarted = Stamp.ToDateTime(SniffOrderRead.BuyOrderExecutionTime(sniffData))

    ##
    # Time when sniff was wrapped (finished)
    ##
    tradeEnded = Stamp.ToDateTime(Sniff.ReadTimeFinished(sniffData))

    duration = tradeEnded - tradeStarted

    minutes = int(duration.seconds / 60)

    days = duration.days
    secs = duration.seconds % 60
    hours = int(minutes / 60)
    mins = minutes % 60

    return '{}d {}H {}M {}S'.format(days, hours, mins, secs) if days > 0 else '{}H {}M {}S'.format(hours, mins, secs)

  def Summary(sniffData):

    buyStatus, sellStatus = Trade.BuySellStatus(sniffData)

    buyPrice = SniffOrderRead.BuyOrderPrice(sniffData)

    buyQty = SniffOrderRead.BuyOrderExecutedQty(sniffData)

    tradeDuration = 'NaN'

    if buyStatus == 4:

      buyInvestment = buyPrice * buyQty

      if sellStatus == 3:

        condition = 'COMPUTED'

        tradeDuration = Trade.DurationString(sniffData)

        limitQty = SniffOrderRead.SellOrderLimitExeQty(sniffData)

        stopQty = SniffOrderRead.SellOrderStopExeQty(sniffData)

        if limitQty > 0:

          sellQty = limitQty

          sellPrice = SniffOrderRead.SellOrderPrice(sniffData)

        else:

          sellQty = stopQty

          sellPrice = SniffOrderRead.SellOrderLimitLossPrice(sniffData)

        sellAmount = sellPrice * sellQty

      else:

        condition = 'ESTIMATED'

        sellPrice = SniffOrderRead.SellOrderTarget(sniffData)

        sellAmount = sellPrice * buyQty

      buyFee = buyInvestment * TRADING_FEE

      sellFee = sellAmount * TRADING_FEE

      totalFee = buyFee + sellFee

      returnedAmount = sellAmount - totalFee

      percent = Helper.SafeDivision((returnedAmount - buyInvestment) * 100, buyInvestment)

      sniffData = Sniff.SetSummary(sniffData, condition, tradeDuration, f'{totalFee:.8f}',
                                                                        f'{buyInvestment:.8f}', 
                                                                        f'{returnedAmount:.8f}',
                                                                        f'{percent:.2f}'
                                  )
    elif buyStatus == 3:

      condition = 'FRAGMENTED'

      buyInvestment = buyPrice * buyQty

      buyFee = buyInvestment * TRADING_FEE

      returnedAmount = buyInvestment - buyFee

      percent = Helper.SafeDivision((returnedAmount - buyInvestment) * 100, buyInvestment)

      sniffData = Sniff.SetSummary(sniffData, condition, f'{buyFee:.8f}',
                                                         f'{buyInvestment:.8f}', 
                                                         f'{returnedAmount:.8f}',
                                                         f'{percent:.2f}')

    else:

      condition = 'SOURCELESS'

      sniffData = Sniff.SetSummaryCondition(sniffData, condition)

    return sniffData

  def Finalize(sniffData, rt_df):

    maxVal, minVal = GetValue.MaxMin(rt_df)

    sniffData = SniffTradeUpdate.MaxMin(sniffData, maxVal, minVal)

    sniffData = TradeLabel.Set(sniffData)

    sniffData = SniffTradeUpdate.Status(sniffData)

    sniffData = Sniff.SetFinishTime(sniffData, Stamp.Create())

    return sniffData

  def WrapUp(sniff, ns, category):

    if category != 'eliminate':

      sniff.data = Trade.Finalize(sniff.data, ns.rt_df)

      sniff.data = Trade.Summary(sniff.data)

      Sniff.SaveData(sniff.data, sniff.market)

      if category == 'target':

        Notify.Ticket(sniff.market, Sniff.ReadSummaryPercent(sniff.data), Sniff.ReadSummaryDuration(sniff.data))

      if relocateFile(sniff.market, sniff.market + '.json', ACTIVE_SNIFF_PATH, WRAPPED_SNIFF_PATH + '/' + category):

        print('Sniff wrapped ' + sniff.market)

    else:

      if removeFile(sniff.market + '.json', ACTIVE_SNIFF_PATH):

        print('Sniff eliminated ' + sniff.market)

    sniff.KillMe()


class TradeLabel(object):

  def Set(sniffData):

    targetReached, stopLossReached, dragBackReached = SniffTradeRead.AllReachedFlags(sniffData)

    if targetReached and not stopLossReached and not dragBackReached:

      label = 'Target'

    elif stopLossReached and not targetReached and not dragBackReached:

      label = 'Stop Limit'

    elif stopLossReached and targetReached and not dragBackReached:

      label = 'Stop Limit to Target'

    elif stopLossReached and dragBackReached and not targetReached:

      label = 'Drag Back'

    elif stopLossReached and dragBackReached and targetReached:

      label = 'Drag Back to Target'

    else:

      label = 'Flat'

    sniffData = SniffTradeUpdate.Label(sniffData, label)

    return sniffData
