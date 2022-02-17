from config.cft.strategy import SELL_MODE

from trade import Trade

from snifforderFunctions import SniffOrderRead
from snifftradeFunctions import SniffTradeRead

from strategy.trade.trade_signal import SignalTrade
from controllers.signals.orders import SignalOrderRead

from apinotifications import FilterNotification, RejectionNotification, SubmitFailureNotification


class Handle():

  def TradeParams(sniff, ns):

    buyStatus = SniffOrderRead.BuyOrderStatus(sniff.data)

    if buyStatus == 1:

      FilterNotification.BuyOrder(sniff.market, sniff.data)

      Trade.WrapUp(sniff, ns, 'cancelled')

  def OrderRejection(sniff, ns): 

    buyStatus, sellStatus = Trade.BuySellStatus(sniff.data)

    if buyStatus == 5:

      RejectionNotification.BuyOrder(sniff.market, sniff.data)

      Trade.WrapUp(sniff, ns, 'rejected')

    elif sellStatus == 4:

      RejectionNotification.SellOrder(sniff.market, sniff.data)

      Trade.WrapUp(sniff, ns, 'pending')

  def SubmitFailure(sniff, ns):

    buyStatus, sellStatus = Trade.BuySellStatus(sniff.data)

    if buyStatus == 2:

      SubmitFailureNotification.BuyOrder(sniff.market, sniff.data)

      Trade.WrapUp(sniff, ns, 'cancelled')

    elif buyStatus == 3:

      SubmitFailureNotification.BuyQuery(sniff.market, sniff.data)

    elif sellStatus == 1:  ## TARGET SET WHEN LIMIT_WAIT

      SubmitFailureNotification.SellOrder(sniff.market, sniff.data)

    elif sellStatus == 2:  ## OPENED FOR LIMIT_WAIT || TARGET SET FOR WAIT_MARKET [LOGGING]

      if SELL_MODE == 'LIMIT_WAIT':

        if not SniffTradeRead.TargetReached(sniff.data):

          SubmitFailureNotification.CancelSellOrder(sniff.market, sniff.data)

        else:

          SubmitFailureNotification.SellQuery(sniff.market, sniff.data)

      else:

        SubmitFailureNotification.SellOrder(sniff.market, sniff.data)

    elif sellStatus == 5:

      SubmitFailureNotification.SellQuery(sniff.market, sniff.data)

    elif sellStatus == 8:

      SubmitFailureNotification.SellOrder(sniff.market, sniff.data)


class HandleSignalOrder():

  def BuyTradeParams(signal):

    buyStage = SignalOrderRead.BuyOrderStage(signal.data)

    if buyStage == 1:

      FilterNotification.BuySignalOrder(signal.data, signal.pair)

      SignalTrade.WrapUp(signal, 'halted')

  def OrderRejection(signal): 

    if SignalOrderRead.BuyOrderStage(signal.data) == 4:

      RejectionNotification.BuySignalOrder(signal.data, signal.pair)

      # SignalTrade.WrapUp(signal, 'rejected') # STRAT 1

      SignalTrade.WrapUp(signal, 'pending') # STRAT 2

    elif SignalOrderRead.SellOrderStage(signal.data) == 4:

      RejectionNotification.SellSignalOrder(signal.data, signal.pair)

      SignalTrade.WrapUp(signal, 'pending')

    elif SignalOrderRead.SwapOrderStage(signal.data) == 4:

      RejectionNotification.SwapSignalOrder(signal.data, signal.pair)

      SignalTrade.WrapUp(signal, 'pending')

  def SubmitFailure(signal):

    buyStage = SignalOrderRead.BuyOrderStage(signal.data)
    sellStage = SignalOrderRead.SellOrderStage(signal.data)
    swapStage = SignalOrderRead.SwapOrderStage(signal.data)

    if buyStage == 1:

      SubmitFailureNotification.BuySignalOrder(signal.data, signal.pair)

      # SignalTrade.WrapUp(signal, 'halted') # STRAT 1

    elif buyStage == 2:

      SubmitFailureNotification.BuySignalQuery(signal.data, signal.pair)

    elif buyStage == 5:

      SubmitFailureNotification.BuySignalCancel(signal.data, signal.pair)

    elif sellStage == 1:

      SubmitFailureNotification.SellSignalOrder(signal.data, signal.pair)

    elif sellStage == 2:

      SubmitFailureNotification.SellSignalQuery(signal.data, signal.pair)

    elif swapStage == 1:

      SubmitFailureNotification.SwapSignalOrder(signal.data, signal.pair)

    elif swapStage == 2:

      SubmitFailureNotification.SwapSignalQuery(signal.data, signal.pair)
