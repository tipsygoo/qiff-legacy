from utilities.helpers import Helper

from controllers.signals.signal import Signal, RawSignal
from controllers.signals.trade import SignalTradeUpdate
from controllers.signals.exchange import SignalExchangeUpdate
from controllers.signals.arbitrage import SignalArbitrageUpdate


class SignalFileProcessing():

  def UpdateArbitrageInfo(signalData, rawSignal):

    market, price = RawSignal.BuyData(rawSignal)
    signalData = SignalArbitrageUpdate.Buy(signalData, market, f'{price:.8f}')

    market, price = RawSignal.SellData(rawSignal)
    signalData = SignalArbitrageUpdate.Sell(signalData, market, f'{price:.8f}')

    market, price, side = RawSignal.SwapData(rawSignal)
    signalData = SignalArbitrageUpdate.Swap(signalData, market, f'{price:.8f}', side)

    margin = RawSignal.Margin(rawSignal)
    signalData = SignalArbitrageUpdate.Margin(signalData, margin)

    return signalData

  def UpdateExchangeInfo(signalData, rawSignal, exInfo):

    market = RawSignal.BuyMarket(rawSignal)
    filters = exInfo[market]['filters']
    precisions = exInfo[market]['precisions']

    signalData = SignalExchangeUpdate.AddMarket(signalData, market)
    signalData = SignalExchangeUpdate.Filters(signalData, market, filters)
    signalData = SignalExchangeUpdate.Precisions(signalData, market, precisions)

    market = RawSignal.SellMarket(rawSignal)
    filters = exInfo[market]['filters']
    precisions = exInfo[market]['precisions']

    signalData = SignalExchangeUpdate.AddMarket(signalData, market)
    signalData = SignalExchangeUpdate.Filters(signalData, market, filters)
    signalData = SignalExchangeUpdate.Precisions(signalData, market, precisions)

    market = RawSignal.SwapMarket(rawSignal)
    filters = exInfo[market]['filters']
    precisions = exInfo[market]['precisions']

    signalData = SignalExchangeUpdate.AddMarket(signalData, market)
    signalData = SignalExchangeUpdate.Filters(signalData, market, filters)
    signalData = SignalExchangeUpdate.Precisions(signalData, market, precisions)

    return signalData

  def UpdateTradeInfo(signalData, rawSignal, quoteAssets):

    market = RawSignal.BuyMarket(rawSignal)

    quoteAsset = Helper.GetQuoteAsset(market, quoteAssets)

    signalData = SignalTradeUpdate.QuoteAsset(signalData, quoteAsset)

    return signalData


class RawSignalProcessing():

  def RemoveActiveSignals(rawSignals):

    newSignals = []

    activeSignals = Signal.GetList()

    for rawSignal in rawSignals:

      pair = RawSignal.CreateSignalPair(rawSignal)

      if pair not in activeSignals:

        newSignals += [rawSignal]

    return newSignals

  def BuildAndSaveSignalFile(rawSignal, quoteAssets, exInfo):

    signalPair = RawSignal.CreateSignalPair(rawSignal)

    signalFile = Signal.Construct(signalPair)

    signalFile[signalPair] = SignalFileProcessing.UpdateArbitrageInfo(signalFile[signalPair], rawSignal)

    signalFile[signalPair] = SignalFileProcessing.UpdateTradeInfo(signalFile[signalPair], rawSignal, quoteAssets)

    signalFile[signalPair] = SignalFileProcessing.UpdateExchangeInfo(signalFile[signalPair], rawSignal, exInfo)

    Signal.Save(signalFile, signalPair)

