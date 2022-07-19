import math

from common.helpers import Helper, Stamp

from notify import Notify

from filesystem.interface import removeFile
from strategy.record_relocation import relocateFile

from controllers.signals.signal import Signal
from controllers.signals.orders import SignalOrderRead
from controllers.signals.trade import SignalTradeUpdate
from controllers.signals.exchange import SignalExchangeRead
from controllers.signals.arbitrage import SignalArbitrageRead

from config.exchange.binance import TRADING_FEE
from config.pdt.directories import ACTIVE_SIGNAL_PATH, SIGNALS_FOLDER


class Filters():

  def LotSizeVerification(signalData, market, quantity):

    LOT_SIZE = SignalExchangeRead.Filters(signalData, market, 'LOT_SIZE')

    stepSize = float(LOT_SIZE['stepSize'])

    inverseStep = str(math.ceil(1/stepSize))

    decimals = len(inverseStep) - 1

    return round(quantity, decimals)


  def Validation(signalData, market, quantity, price):

    LOT_SIZE = SignalExchangeRead.Filters(signalData, market, 'LOT_SIZE')

    MIN_NOTIONAL = SignalExchangeRead.Filters(signalData, market, 'MIN_NOTIONAL')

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


class SignalTrade():

  def DurationString(signalData):

    ##
    # Time when Signal File was created (executed)
    ##
    tradeStarted = Stamp.ToDateTime(Signal.ReadStartTime(signalData))

    ##
    # Time when Signal File was closed (finished)
    ##
    tradeEnded = Stamp.ToDateTime(Signal.ReadEndTime(signalData))

    duration = tradeEnded - tradeStarted

    minutes = int(duration.seconds / 60)

    days = duration.days
    secs = duration.seconds % 60
    hours = int(minutes / 60)
    mins = minutes % 60


    if days > 0:

      return '{}d {}H {}M {}S'.format(days, hours, mins, secs)

    else:

      return '{}H {}M {}S'.format(hours, mins, secs)

  def Summary(signalData):

    tradeDuration = SignalTrade.DurationString(signalData)

    investedAmount = SignalOrderRead.BuyOrderCmlQuantity(signalData)

    soldAmount = SignalOrderRead.SellOrderExecutedQty(signalData) * SignalArbitrageRead.BuyPrice(signalData)

    if SignalArbitrageRead.SwapSide(signalData) == 'BUY':

      returnedAmount = SignalOrderRead.SwapOrderExecutedQty(signalData)

    else:

      returnedAmount = SignalOrderRead.SwapOrderCmlQuantity(signalData)

    fees = (investedAmount + soldAmount + returnedAmount) * TRADING_FEE

    profit = Helper.SafeDivision((returnedAmount - investedAmount - fees) * 100, investedAmount)

    signalData = Signal.SetSummary(signalData, tradeDuration, f'{investedAmount:.8f}', 
                                                              f'{returnedAmount:.8f}',
                                                              f'{fees:.8f}',
                                                              f'{profit:.2f}')

    return signalData

  def Finalize(signalData):

    signalData = SignalTradeUpdate.Stage(signalData)

    signalData = Signal.SetFinishTime(signalData, Stamp.Create())

    return signalData

  def WrapUp(signal, category):

    removeFile(signal.pair + '.swap', ACTIVE_SIGNAL_PATH)

    if category != 'eliminate':

      signal.data = SignalTrade.Finalize(signal.data)

      signal.data = SignalTrade.Summary(signal.data)

      Signal.SaveData(signal.data, signal.pair)

      if category == 'complete':

        Notify.SignalTicket(
                            signal.pair,
                            Signal.ReadSummaryProfit(signal.data),
                            Signal.ReadSummaryDuration(signal.data)
                           )

      if relocateFile(signal.pair, signal.pair + '.json', ACTIVE_SIGNAL_PATH, SIGNALS_FOLDER + '/' + category):

        print('Signal closed ' + signal.pair)

    else:

      if removeFile(signal.pair + '.json', ACTIVE_SIGNAL_PATH):

        print('Signal eliminated ' + signal.pair)

    signal.KillMe()
