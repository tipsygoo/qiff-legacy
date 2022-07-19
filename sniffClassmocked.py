import urllib3, certifi

from time import sleep
from multiprocessing import Process, Queue, Manager

from trade import Trade

from swiping import Swiping

from targets import SellTargets
from dataframes import DataFrame

from indicators import Indicators
from subprocesses import SubProcess

from predictiondata import PredictionData
from klineconversionClass import KlineConvertion

from sniffFunctions import Sniff
from snifforderFunctions import SniffOrderRead
from snifftradeFunctions import SniffTradeRead, SniffTradeUpdate

from config.cft.strategy import SWIPING_ACTIVE
from config.cft.directories import TEMP_SNIFF_DATA_PATH
from config.cft.indicators import TRADE_INTERVAL, UPPER_INTERVAL

from filesystem.files_io import readPickle, writePickle
from filesystem.interface import listDir, makeDirectory, removeFolderRecursively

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

    if SniffTradeRead.Status(self.data) == 0 and not self.Initialize(ns):

      print('Could not initialized sniff: ' + self.market)

      Trade.WrapUp(self, ns, 'initerror')

    while not self.qiffEnv.wsActive:

      sleep(1)

    while self.imAlive and self.qiffEnv.strategyMonitor and not self.qiffEnv.strategyRestart:

      if not self.jsonQ.empty():

        inspectMarket = True

        ns.df, ns.rt_df = DataFrame.UpdateKlines(self, ns.df, ns.rt_df)

        tradeStatus = SniffTradeRead.Status(self.data)

        if tradeStatus == 0:                                                ## INSPECTING TRADE (0)

          if self.market in self.qiffEnv.topMarkets:

            if SWIPING_ACTIVE:

              inspectMarket = False

              swipingPosition = Swiping.Position(self.qiffEnv.topsTimeStamp, self.qiffEnv.swipingPositions)

              if swipingPosition == Sniff.ReadSwipingPosition(self.data):

                self.ProcessIndicators(ns) ; inspectMarket = True

            else:

              self.ProcessIndicators(ns)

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

        sleep(1)   # (0.0006, 1]

    self.jsonQ.close()

    if self.qiffEnv.strategyRestart and SniffTradeRead.Status(self.data) == 0:

      self.StoreData(ns)

    print('Process terminated -> ' + self.sniffer_p.name + ' ' + str(self.sniffer_p.pid))

  def Initialize(self, ns):

    if not (self.market in listDir(TEMP_SNIFF_DATA_PATH)):

      self.InitializeData(ns)

      print('Initialized => ' + self.market)

    else:

      self.LoadData(ns)
      self.EraseData()

      print('Loaded => ' + self.market)

    return all([not ns.df.empty, not ns.u_df.empty])

  def InitializeData(self, ns):

    df = DataFrame.ConstructWithKlines(self.market, TRADE_INTERVAL, ns.df)
    ns.df, ns.rt_df = DataFrame.UpdateKlines(self, df, ns.rt_df)

    ns.u_df = DataFrame.ConstructWithKlines(self.market, UPPER_INTERVAL, ns.u_df)

    SubProcess.ComputeIndicators(self.market, ns)
    Indicators.Update(ns)

    SubProcess.ComputeIndicators(self.market, ns, upperIndicators = True)
    Indicators.Update(ns, upperIndicators = True)

  def LoadData(self, ns):

    ns.df = readPickle(TEMP_SNIFF_DATA_PATH + '/' + self.market, 'ns-df')
    ns.u_df = readPickle(TEMP_SNIFF_DATA_PATH + '/' + self.market, 'ns-u_df')

  def EraseData(self):

    removeFolderRecursively(self.market, TEMP_SNIFF_DATA_PATH)

  def StoreData(self, ns):

    if makeDirectory(self.market, TEMP_SNIFF_DATA_PATH):

      writePickle(TEMP_SNIFF_DATA_PATH + '/' + self.market, 'ns-df', ns.df)
      writePickle(TEMP_SNIFF_DATA_PATH + '/' + self.market, 'ns-u_df', ns.u_df)

  def ProcessIndicators(self, ns):

    self.ProcessTradeIndicators(ns)

    self.ProcessUpperIndicators(ns)

    self.data, self.predictionData = PredictionData.CreateDataList(self, ns.df, ns.u_df)

  def ProcessTradeIndicators(self, ns):

    SubProcess.ComputeIndicators(self.market, ns, isPartial = True)

    Indicators.AssignToLastRow(ns)

  def ProcessUpperIndicators(self, ns):

    df = KlineConvertion.ConvertTo15M(ns.df)

    ns.u_df = DataFrame.UpdateUpperKlines(df, ns.u_df)

    SubProcess.ComputeIndicators(self.market, ns, upperIndicators = True, isPartial = True)

    Indicators.AssignToLastRow(ns, upperIndicators = True)

  def KillMe(self):

    self.imAlive = False

