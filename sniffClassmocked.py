import urllib3, certifi

from time import sleep
from multiprocessing import Process, Queue, Manager

from trade import Trade

from swipingtechnic import Swiping

from targets import SellTargets
from dataframes import SniffFrames

from indicators import Indicators
from subprocesses import SubProcess

from predictiondata import PredictionData
from klineconversionClass import KlineConvertion

from sniffFunctions import Sniff
from snifforderFunctions import SniffOrderRead
from snifftradeFunctions import SniffTradeRead, SniffTradeUpdate

from config import tradeInterval, upperInterval
from config import swipingActive, simultaneousSniffers


from tradeinspectionmocked import marketInspection


class SniffClass:

  def __init__(self, qiffEnv, market, sniffData, df, rt_df):   ## rt_df -> RealTime_DataFrame

    self.qiffEnv = qiffEnv

    self.market = market

    self.data = sniffData

    self.df = df

    self.rt_df = rt_df

    self.jsonQ = Queue()

    self.imAlive = True

    self.lastKl = 0

    self.predictionData = []

    self.http = urllib3.PoolManager(cert_reqs='CERT_REQUIRED', ca_certs = certifi.where()) 

    self.sniffer_p = Process(name= 'p[' + self.market + '@Sniffer]' , target = self.Sniffer)

  def Sniffer(self):

    ns = Manager().Namespace()

    ns.df = self.df

    ns.u_df = self.df

    ns.rt_df = self.rt_df

    if self.Initialize(ns):

      print('Initialized => ' + self.market)

    else:

      print('Could not initialized sniff: ' + self.market)

      Trade.WrapUp(self, ns, 'eliminate')

    while self.imAlive and self.qiffEnv.strategyMonitor and not self.qiffEnv.strategyRestart:

      if not self.jsonQ.empty():

        inspectMarket = True

        ns.df, ns.rt_df = SniffFrames.UpdateKlines(self, ns.df, ns.rt_df)

        tradeStatus = SniffTradeRead.Status(self.data)

        if tradeStatus == 0:                                                ## INSPECTING TRADE (0)

          if self.market in self.qiffEnv.topMarkets:

            if swipingActive:

              inspectMarket = False

              swipingPosition = Swiping.Position(self.qiffEnv.topsTimeStamp, self.qiffEnv.swipingPositions)

              if swipingPosition == Sniff.ReadSwipingPosition(self.data):

                self.Process(ns) ; inspectMarket = True

            else:

              self.Process(ns)

          else:

            Trade.WrapUp(self, ns, 'eliminate')

        elif tradeStatus == 1:                                              ## TRADE PREDICTED (1)

          buyOrderStatus = SniffOrderRead.BuyOrderStatus(self.data)

          if buyOrderStatus == 3 or buyOrderStatus == 4:

            self.data = SellTargets.Compute(self.data)

            self.data = SniffTradeUpdate.Status(self.data)                    ## TO LOGGING (2)

            Sniff.SaveData(self.data, self.market)

        if self.imAlive and inspectMarket:
          
          marketInspection(self, ns)

        elif self.imAlive and not inspectMarket:

          sleep(1) # 0.5

      else:

        sleep(1)  # (0.0006, 1]

    self.jsonQ.close()

    print('Process terminated -> ' + self.sniffer_p.name + ' ' + str(self.sniffer_p.pid))

  def Initialize(self, ns):

    df = SniffFrames.ConstructWithKlines(self.market, tradeInterval, ns.df)
    ns.df, ns.rt_df = SniffFrames.UpdateKlines(self, df, ns.rt_df)

    ns.u_df = SniffFrames.ConstructWithKlines(self.market, upperInterval, ns.u_df)

    SubProcess.ComputeIndicators(self.market, ns)
    Indicators.Update(ns)

    SubProcess.ComputeIndicators(self.market, ns, upperIndicators = True)
    Indicators.Update(ns, upperIndicators = True)

    return all([not ns.df.empty, not ns.u_df.empty])

  def Process(self, ns):

    self.ProcessTradeIndicators(ns)

    self.ProcessUpperIndicators(ns)

    self.data, self.predictionData = PredictionData.Process(self, ns.df, ns.u_df)

  def ProcessTradeIndicators(self, ns):

    SubProcess.ComputeIndicators(self.market, ns, isPartial = True)

    Indicators.AssignToLastRow(ns)

  def ProcessUpperIndicators(self, ns):

    df = KlineConvertion.ConvertTo15M(ns.df)

    ns.u_df = SniffFrames.UpdateUpperKlines(df, ns.u_df)

    SubProcess.ComputeIndicators(self.market, ns, upperIndicators = True, isPartial = True)

    Indicators.AssignToLastRow(ns, upperIndicators = True)

  def KillMe(self):

    self.imAlive = False

