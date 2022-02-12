import pandas as pd
from multiprocessing import Process, Queue, Manager

from labels import LBL

from binance import Binance
from dataframes import DataFrame

from indicatorsdigest import Digest
from analyze import AnalyzeMarket, AnalyzeIndicator

from indicators import Indicators, Klines

from subprocesses import SubProcess

from ktheaders import klinesOriginalHeaders


class MarketIndicators(object):

  def __init__(self, market, df, intervals):

    self.market = market

    self.q = Queue()

    self.intervalDict = self.IntervalsForDict(intervals)

    for interval in intervals: 

      self.intervalDict[interval]['df'] = df.copy()
      
      self.intervalDict[interval]['initialize_P'] = self.SetInitialize_P(interval)
       
  def SetInitialize_P(self, interval) :
      
    name = 'p[' + self.market + '@initialize_' + interval + ']'

    target = self.Initialize
    
    args = [interval]
    
    process = Process(name = name, target = target, args = args)

    return process

  def Initialize(self, interval):
      
    ns = Manager().Namespace()

    ns.df = self.intervalDict[interval]['df']

    ns.price = 0

    response, connFlag = Binance.GetKlines(self.market, interval)

    if connFlag:

      klineDF = DataFrame.Construct(response, klinesOriginalHeaders)

      Klines.AssignKlDfToNsDf(self.market, interval, klineDF, ns)

    Indicators.Assign(ns) # Do I really need this step????

    SubProcess.ComputeIndicators(self.market, ns)
    
    Indicators.Update(ns)
    
    self.Results(ns.df, interval)
           
  def IntervalsForDict(self, intervals):

    intervalsForDict = []

    for interval in intervals:
      
      intervalsForDict.append((interval, {}))

    return dict(intervalsForDict)

  def Results(self, df, interval):    

    lastPrice = Digest.LastPrice(df)

    MaxMin = Digest.MaxMin(df)

    macdDataAll = Digest.MACD(df)
    macdResults = AnalyzeIndicator.MACD(macdDataAll)

    rsiFlag, rsiLevel = AnalyzeIndicator.RSI(df)
    lastRSI = Digest.LastRSI(df)
    rsiResults = lastRSI, rsiFlag, rsiLevel

    emaRefResults = AnalyzeIndicator.EMAReference(df)
    emaSupportResults = AnalyzeIndicator.EMASupport(df, emaRefResults[0], macdDataAll)

    marketSentiment = AnalyzeMarket.Sentiment(df, macdDataAll, emaRefResults, emaSupportResults)

    results = (lastPrice, emaRefResults, emaSupportResults, rsiResults, macdResults, marketSentiment, MaxMin)

    self.q.put((interval, results))

