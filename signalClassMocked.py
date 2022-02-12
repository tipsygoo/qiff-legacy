from time import sleep

from multiprocessing import Process

from signalFunctionsTrade import SignalTradeUpdate, SignalTradeRead

from tradeSignalInspectionMocked import testTradeParams, mergeAndComplete
from tradeSignalInspectionMocked import buyMarketInspection, sellMarketInspection, swapMarketInspection

from divergenceConfig import TRADE_STAGE


class SignalClass:

  def __init__(self, marketPair, signalData):

    self.pair = marketPair

    self.data = signalData

    self.imAlive = True

    self.signal_p = Process(name = 'p[' + marketPair + '@TradeSignal]' , target = self.TradeSignal)

  def TradeSignal(self):

    self.ConstructSubProcess()

    while self.imAlive:

      stage = SignalTradeRead.Stage(self.data)

      if TRADE_STAGE[stage] == 'TEST_PARAMS':

        testTradeParams(self)

      elif TRADE_STAGE[stage] == 'SWAP':

        self.swap_p.start()

        self.data = SignalTradeUpdate.Stage(self.data)

      elif TRADE_STAGE[stage] == 'BUY':

        buyMarketInspection(self)

      elif TRADE_STAGE[stage] == 'SELL':

        sellMarketInspection(self)

      elif TRADE_STAGE[stage] == 'MERGE':

        mergeAndComplete(self)

        sleep(30)

    print('Process terminated -> ' + self.signal_p.name + ' ' + str(self.signal_p.pid))

  def ConstructSubProcess(self):

    self.swap_p = Process(name = 'p[' + self.pair + '@swapMarketInspection]' , target = swapMarketInspection, args=[self], daemon=True)

  def KillMe(self):

    self.imAlive = False
