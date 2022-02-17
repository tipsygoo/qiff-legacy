from notify import Notify
from utilities.helpers import Helper

from sniffFunctions import Sniff
from snifftradeFunctions import SniffTradeRead
from snifforderFunctions import SniffOrderUpdate, SniffOrderRead

from controllers.signals.signal import Signal
from controllers.signals.arbitrage import SignalArbitrageRead
from controllers.signals.orders import SignalOrderUpdate, SignalOrderRead

from config.strategy.pdt import ORDER_STAGE
from config.cft.strategy import BUY_ORDER_STAGE, SELL_ORDER_STAGE


class FilterNotification(object):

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
                                  'Status: ' + BUY_ORDER_STAGE[status],
                                  'Qty: ' + str(qty),
                                  'Price: ' + f'{price:.8f}'
                                  ])

      Notify.Send(message)

      SniffOrderUpdate.BuyErrorLogNotify(sniffData, False)

      Sniff.SaveData(sniffData, market)


  def BuySignalOrder(signalData, marketPair):

    buyMarket, price = SignalArbitrageRead.Buy(signalData)
    stage = SignalOrderRead.BuyOrderStage(signalData)
    qty = SignalOrderRead.BuyOrderQuantity(signalData)

    recentErrorMsg = Helper.ParseLastOrderError(SignalOrderRead.BuyErrorLogString(signalData))

    if SignalOrderRead.BuyErrorLogNotify(signalData):

      message = Notify.SetMessage([
                                  '<b>BUY DVG ORDER PARAMS FAIL</b>',
                                  '<i>' + recentErrorMsg + '</i>',
                                   marketPair,
                                  '<i>Singal halted</i>'
                                  'Market: ' + buyMarket,
                                  'Status: ' + ORDER_STAGE[stage],
                                  'Qty: ' + str(qty),
                                  'Price: ' + f'{price:.8f}'
                                  ])

      Notify.Send(message)

      SignalOrderUpdate.BuyErrorLogNotify(signalData, False)

      Signal.SaveData(signalData, marketPair)


class RejectionNotification(object):

  def BuyOrder(market, sniffData):

    status = SniffOrderRead.BuyOrderStatus(sniffData)
    qty = SniffTradeRead.Quantity(sniffData)
    price = SniffTradeRead.StartingPrice(sniffData)

    message = Notify.SetMessage([
                                 '<b>BUY ORDER REJECTION</b>',
                                 'Market: ' + market,
                                 'Status: ' + BUY_ORDER_STAGE[status],
                                 'Qty: ' + str(qty),
                                 'Price: ' + f'{price:.8f}'
                                ])

    Notify.Send(message)


  def BuySignalOrder(signalData, marketPair):

    buyMarket, price = SignalArbitrageRead.Buy(signalData)
    stage = SignalOrderRead.BuyOrderStage(signalData)
    qty = SignalOrderRead.BuyOrderQuantity(signalData)

    message = Notify.SetMessage([
                                 '<b>BUY DVG ORDER API REJECTED</b>',
                                  marketPair,
                                 '<i>Signal rejected</i>',
                                 'Market: ' + buyMarket,
                                 'Status: ' + ORDER_STAGE[stage],
                                 'Qty: ' + f'{qty:.8f}',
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
                                 'Status: ' + SELL_ORDER_STAGE[status],
                                 'Type: ' + orderType,
                                 'Qty: ' + str(qty),
                                 'Target: ' + f'{target:.8f}',
                                 'Buy Order ID: ' + str(orderId)
                                ])

    Notify.Send(message)


  def SellSignalOrder(signalData, marketPair):

    sellMarket, price = SignalArbitrageRead.Sell(signalData)
    stage = SignalOrderRead.SellOrderStage(signalData)
    qty = SignalOrderRead.SellOrderQuantity(signalData)

    message = Notify.SetMessage([
                                 '<b>SELL DVG ORDER API REJECTED</b>',
                                  marketPair,
                                 '<i>Signal is pending</i>',
                                 'Market: ' + sellMarket,
                                 'Status: ' + ORDER_STAGE[stage],
                                 'Qty: ' + f'{qty:.8f}',
                                 'Price: ' + f'{price:.8f}'
                                ])

    Notify.Send(message)

  def SwapSignalOrder(signalData, marketPair):

    swapMarket, price = SignalArbitrageRead.Swap(signalData)
    stage = SignalOrderRead.SwapOrderStage(signalData)
    qty = SignalOrderRead.SwapOrderQuantity(signalData)

    message = Notify.SetMessage([
                                 '<b>SWAP DVG ORDER API REJECTED</b>',
                                  marketPair,
                                 '<i>Signal is pending</i>',
                                 'Market: ' + swapMarket,
                                 'Status: ' + ORDER_STAGE[stage],
                                 'Qty: ' + f'{qty:.8f}',
                                 'Price: ' + f'{price:.8f}'
                                ])

    Notify.Send(message)


class SubmitFailureNotification(object):

  def BuyOrder(market, sniffData):

    status = SniffOrderRead.BuyOrderStatus(sniffData)

    recentErrorMsg = Helper.ParseLastOrderError(SniffOrderRead.BuyErrorLogString(sniffData))

    if SniffOrderRead.BuyErrorLogNotify(sniffData):

      message = Notify.SetMessage([
                                  '<b>BUY ORDER SUBMIT FAILURE</b>',
                                  '<i>' + recentErrorMsg + '</i>',
                                  'Trade cancelled',
                                  'Market: ' + market,
                                  'Status: ' + BUY_ORDER_STAGE[status]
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
                                  'Status: ' + BUY_ORDER_STAGE[status],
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
                                  'Status: ' + SELL_ORDER_STAGE[status],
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
                                  'Status: ' + SELL_ORDER_STAGE[status],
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
                                  'Status: ' + SELL_ORDER_STAGE[status],
                                  'Sell Order ID: ' + str(orderId),
                                  ]) 

      Notify.Send(message)

      SniffOrderUpdate.SellErrorLogNotify(sniffData, False)

      Sniff.SaveData(sniffData, market)


  def BuySignalOrder(signalData, marketPair):

    stage = SignalOrderRead.BuyOrderStage(signalData)

    buyMarket = SignalArbitrageRead.BuyMarket(signalData)

    recentErrorMsg = Helper.ParseLastOrderError(SignalOrderRead.BuyErrorLogString(signalData))

    if SignalOrderRead.BuyErrorLogNotify(signalData):

      message = Notify.SetMessage([
                                  '<b>BUY DVG ORDER SUBMIT FAILURE</b>',
                                  '<i>' + recentErrorMsg + '</i>',
                                   marketPair,
                                  '<i>Signal Halted</i>',
                                  'Market: ' + buyMarket,
                                  'Status: ' + ORDER_STAGE[stage]
                                  ])

      Notify.Send(message)

      SignalOrderUpdate.BuyErrorLogNotify(signalData, False)

      Signal.SaveData(signalData, marketPair)

  def BuySignalQuery(signalData, marketPair):

    stage = SignalOrderRead.BuyOrderStage(signalData)

    orderId = SignalOrderRead.BuyOrderId(signalData)

    buyMarket = SignalArbitrageRead.BuyMarket(signalData)

    recentErrorMsg = Helper.ParseLastOrderError(SignalOrderRead.BuyErrorLogString(signalData))

    if SignalOrderRead.BuyErrorLogNotify(signalData):

      message = Notify.SetMessage([
                                  '<b>BUY DVG QUERY SUBMIT FAILURE</b>',
                                  '<i>' + recentErrorMsg + '</i>',
                                   marketPair,
                                  'Market: ' + buyMarket,
                                  'Status: ' + ORDER_STAGE[stage],
                                  'Buy Order ID: ' + str(orderId)
                                  ])

      Notify.Send(message)

      SignalOrderUpdate.BuyErrorLogNotify(signalData, False)

      Signal.SaveData(signalData, marketPair)

  def SellSignalOrder(signalData, marketPair):

    stage = SignalOrderRead.SellOrderStage(signalData)

    sellMarket = SignalArbitrageRead.SellMarket(signalData)

    recentErrorMsg = Helper.ParseLastOrderError(SignalOrderRead.SellErrorLogString(signalData))

    if SignalOrderRead.SellErrorLogNotify(signalData):

      message = Notify.SetMessage([
                                  '<b>SELL DVG ORDER SUBMIT FAILURE</b>',
                                  '<i>' + recentErrorMsg + '</i>',
                                   marketPair,
                                  'Market: ' + sellMarket,
                                  'Status: ' + ORDER_STAGE[stage]
                                  ])

      Notify.Send(message)

      SignalOrderUpdate.SellErrorLogNotify(signalData, False)

      Signal.SaveData(signalData, marketPair)

  def SellSignalQuery(signalData, marketPair):

    stage = SignalOrderRead.SellOrderStage(signalData)

    orderId = SignalOrderRead.SellOrderId(signalData)

    sellMarket = SignalArbitrageRead.SellMarket(signalData)

    recentErrorMsg = Helper.ParseLastOrderError(SignalOrderRead.SellErrorLogString(signalData))

    if SignalOrderRead.SellErrorLogNotify(signalData):

      message = Notify.SetMessage([
                                  '<b>SELL DVG QUERY SUBMIT FAILURE</b>',
                                  '<i>' + recentErrorMsg + '</i>',
                                   marketPair,
                                  'Market: ' + sellMarket,
                                  'Status: ' + ORDER_STAGE[stage],
                                  'Sell Order ID: ' + str(orderId)
                                  ])

      Notify.Send(message)

      SignalOrderUpdate.SellErrorLogNotify(signalData, False)

      Signal.SaveData(signalData, marketPair)

  def SwapSignalOrder(signalData, marketPair):

    stage = SignalOrderRead.SwapOrderStage(signalData)

    swapMarket = SignalArbitrageRead.SwapMarket(signalData)

    recentErrorMsg = Helper.ParseLastOrderError(SignalOrderRead.SwapErrorLogString(signalData))

    if SignalOrderRead.SwapErrorLogNotify(signalData):

      message = Notify.SetMessage([
                                  '<b>SWAP DVG ORDER SUBMIT FAILURE</b>',
                                  '<i>' + recentErrorMsg + '</i>',
                                   marketPair,
                                  'Market: ' + swapMarket,
                                  'Status: ' + ORDER_STAGE[stage]
                                  ])

      Notify.Send(message)

      SignalOrderUpdate.SwapErrorLogNotify(signalData, False)

      Signal.SaveData(signalData, marketPair)

  def SwapSignalQuery(signalData, marketPair):

    stage = SignalOrderRead.SwapOrderStage(signalData)

    orderId = SignalOrderRead.SwapOrderId(signalData)

    swapMarket = SignalArbitrageRead.SwapMarket(signalData)

    recentErrorMsg = Helper.ParseLastOrderError(SignalOrderRead.SwapErrorLogString(signalData))

    if SignalOrderRead.SwapErrorLogNotify(signalData):

      message = Notify.SetMessage([
                                  '<b>SWAP DVG QUERY SUBMIT FAILURE</b>',
                                  '<i>' + recentErrorMsg + '</i>',
                                   marketPair,
                                  'Market: ' + swapMarket,
                                  'Status: ' + ORDER_STAGE[stage],
                                  'Swap Order ID: ' + str(orderId)
                                  ])

      Notify.Send(message)

      SignalOrderUpdate.SwapErrorLogNotify(signalData, False)

      Signal.SaveData(signalData, marketPair)

  def BuySignalCancel(signalData, marketPair):

    stage = SignalOrderRead.BuyOrderStage(signalData)

    orderId = SignalOrderRead.BuyOrderId(signalData)

    buyMarket = SignalArbitrageRead.BuyMarket(signalData)

    recentErrorMsg = Helper.ParseLastOrderError(SignalOrderRead.BuyErrorLogString(signalData))

    if SignalOrderRead.BuyErrorLogNotify(signalData):

      message = Notify.SetMessage([
                                  '<b>CANCEL DVG BUY ORDER SUBMIT FAILURE</b>',
                                  '<i>' + recentErrorMsg + '</i>',
                                   marketPair,
                                  'Market: ' + buyMarket,
                                  'Status: ' + ORDER_STAGE[stage],
                                  'Buy Order ID: ' + str(orderId),
                                  ]) 

      Notify.Send(message)

      SignalOrderUpdate.SellErrorLogNotify(signalData, False)

      Signal.SaveData(signalData, marketPair)

