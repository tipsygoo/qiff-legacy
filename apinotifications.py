from formatting import Text
from notify import Notify
from helpers import Helper

from sniffFunctions import Sniff
from snifforderFunctions import SniffOrderUpdate, SniffOrderRead
from snifftradeFunctions import SniffTradeRead

from config import buyStatus, sellStatus


class FilterNotification(object):

  def __init__(self):
    pass

  def BuyOrder(market, sniffData):

    status = SniffOrderRead.BuyOrderStatus(sniffData)
    qty = SniffTradeRead.Quantity(sniffData)
    price = SniffTradeRead.StartingPrice(sniffData)

    recentErrorMsg = Helper.ParseLastOrderError(SniffOrderRead.BuyErrorLogString(sniffData))

    if SniffOrderRead.BuyErrorLogNotify(sniffData):

      message = Notify.SetMessage([
                                  '<b>BUY ORDER PARAMS FAIL</b>',
                                  '<i>' + recentErrorMsg + '</i>',
                                  'Market: ' + market,
                                  'Status: ' + buyStatus[status],
                                  'Qty: ' + str(qty),
                                  'Price: ' + f'{price:.8f}'
                                  ])

      Notify.Send(message)

      SniffOrderUpdate.BuyErrorLogNotify(sniffData, False)

      Sniff.SaveData(sniffData, market)

class RejectionNotification(object):

  def __init__(self):
    pass

  def BuyOrder(market, sniffData):

    status = SniffOrderRead.BuyOrderStatus(sniffData)
    qty = SniffTradeRead.Quantity(sniffData)
    price = SniffTradeRead.StartingPrice(sniffData)

    message = Notify.SetMessage([
                                 '<b>BUY ORDER REJECTION</b>',
                                 'Market: ' + market,
                                 'Status: ' + buyStatus[status],
                                 'Qty: ' + str(qty),
                                 'Price: ' + f'{price:.8f}'
                                ])

    Notify.Send(message)

  def SellOrder(market, sniffData):

    status = SniffOrderRead.SellOrderStatus(sniffData)
    orderType = SniffOrderRead.SellOrderType(sniffData)
    qty = SniffOrderRead.BuyOrderExecutedQty(sniffData)
    target = SniffOrderRead.SellOrderTarget(sniffData)
    orderId = SniffOrderRead.BuyOrderId(sniffData)

    message = Notify.SetMessage([
                                 '<b>SELL ORDER REJECTION</b>',
                                 '<i>Complete pending trade</i>',
                                 'Market: ' + market,
                                 'Status: ' + sellStatus[status],
                                 'Type: ' + orderType,
                                 'Qty: ' + str(qty),
                                 'Target: ' + f'{target:.8f}',
                                 'Buy Order ID: ' + str(orderId)
                                ])

    Notify.Send(message)

class SubmitFailureNotification(object):

  def __init__(self):
    pass

  def BuyOrder(market, sniffData):

    status = SniffOrderRead.BuyOrderStatus(sniffData)

    recentErrorMsg = Helper.ParseLastOrderError(SniffOrderRead.BuyErrorLogString(sniffData))

    if SniffOrderRead.BuyErrorLogNotify(sniffData):

      message = Notify.SetMessage([
                                  '<b>BUY ORDER SUBMIT FAILURE</b>',
                                  '<i>' + recentErrorMsg + '</i>',
                                  'Trade cancelled',
                                  'Market: ' + market,
                                  'Status: ' + buyStatus[status]
                                  ])

      Notify.Send(message)

      SniffOrderUpdate.BuyErrorLogNotify(sniffData, False)

      Sniff.SaveData(sniffData, market)

  def BuyQuery(market, sniffData):

    status = SniffOrderRead.BuyOrderStatus(sniffData)

    orderId = SniffOrderRead.BuyOrderId(sniffData)

    recentErrorMsg = Helper.ParseLastOrderError(SniffOrderRead.BuyErrorLogString(sniffData))

    if SniffOrderRead.BuyErrorLogNotify(sniffData):

      message = Notify.SetMessage([
                                  '<b>BUY QUERY SUBMIT FAILURE</b>',
                                  '<i>' + recentErrorMsg + '</i>',
                                  'Market: ' + market,
                                  'Status: ' + buyStatus[status],
                                  'Buy Order ID: ' + str(orderId)
                                  ])

      Notify.Send(message)

      SniffOrderUpdate.BuyErrorLogNotify(sniffData, False)

      Sniff.SaveData(sniffData, market)
  
  def SellOrder(market, sniffData):

    status = SniffOrderRead.SellOrderStatus(sniffData)
    orderType = SniffOrderRead.SellOrderType(sniffData)
    qty = SniffOrderRead.BuyOrderExecutedQty(sniffData)
    target = SniffOrderRead.SellOrderTarget(sniffData)
    orderId = SniffOrderRead.BuyOrderId(sniffData)

    recentErrorMsg = Helper.ParseLastOrderError(SniffOrderRead.SellErrorLogString(sniffData))

    if SniffOrderRead.SellErrorLogNotify(sniffData):

      message = Notify.SetMessage([
                                  '<b>SELL ORDER SUBMIT FAILURE</b>',
                                  '<i>' + recentErrorMsg + '</i>',
                                  'Market: ' + market,
                                  'Status: ' + sellStatus[status],
                                  'Type: ' + orderType,
                                  'Qty: ' + str(qty),
                                  'Target: ' + f'{target:.8f}',
                                  'Buy Order ID: ' + str(orderId)
                                  ])

      Notify.Send(message)

      SniffOrderUpdate.SellErrorLogNotify(sniffData, False)

      Sniff.SaveData(sniffData, market)
  
  def SellQuery(market, sniffData):

    status = SniffOrderRead.SellOrderStatus(sniffData)

    orderId = SniffOrderRead.SellOrderListId(sniffData)

    recentErrorMsg = Helper.ParseLastOrderError(SniffOrderRead.SellErrorLogString(sniffData))

    if SniffOrderRead.SellErrorLogNotify(sniffData):

      message = Notify.SetMessage([
                                  '<b>SELL QUERY SUBMIT FAILURE</b>',
                                  '<i>' + recentErrorMsg + '</i>',
                                  'Market: ' + market,
                                  'Status: ' + sellStatus[status],
                                  'Sell Order ID: ' + str(orderId)
                                  ])

      Notify.Send(message)

      SniffOrderUpdate.SellErrorLogNotify(sniffData, False)

      Sniff.SaveData(sniffData, market)

  def CancelSellOrder(market, sniffData):

    status = SniffOrderRead.SellOrderStatus(sniffData)

    orderId = SniffOrderRead.SellOrderListId(sniffData)

    recentErrorMsg = Helper.ParseLastOrderError(SniffOrderRead.SellErrorLogString(sniffData))

    if SniffOrderRead.SellErrorLogNotify(sniffData):

      message = Notify.SetMessage([
                                  '<b>CANCEL SELL ORDER SUBMIT FAILURE</b>',
                                  '<i>' + recentErrorMsg + '</i>',
                                  'Market: ' + market,
                                  'Status: ' + sellStatus[status],
                                  'Sell Order ID: ' + str(orderId),
                                  ]) 

      Notify.Send(message)

      SniffOrderUpdate.SellErrorLogNotify(sniffData, False)

      Sniff.SaveData(sniffData, market)

