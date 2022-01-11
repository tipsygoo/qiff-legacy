import pandas as pd
from multiprocessing import Process, Queue, Manager

from labels import LBL

from digestindicators import Digest
from analyzeindicators import Analyze
from analyzemarket import AnalyzeMarket

from indicators import Indicators, Klines

from subprocesses import SubProcess


class MarketIndicators(object):

  def __init__(self, market, df):
    
    self.market = market

    self.df = df

  def Initialize(self, interval, df):
      
    ns = Manager().Namespace()

    ns.df = self.df

    Klines.AssignKlDfToNsDf(self.market, interval, df, ns)

    Indicators.Assign(ns) # Do I really need this step????

    SubProcess.ComputeIndicators(self.market, ns)
    
    Indicators.Update(ns)
    
    return self.Results(ns.df, interval)
   
  def Results(self, df, interval):

    price = Digest.LastPrice(df)

    MaxMin = Digest.MaxMin(df)

    macdDataAll = Digest.MACD(df)

    indicators = AnalyzeMarket.Data(df, macdDataAll)

    emaRefResults = Analyze.EMAReference(df)

    emaSupportResults = Analyze.EMASupport(df, emaRefResults[0], macdDataAll)

    marketSentiment = AnalyzeMarket.Sentiment(df, macdDataAll, emaRefResults, emaSupportResults)

    return  price, indicators, marketSentiment, MaxMin

