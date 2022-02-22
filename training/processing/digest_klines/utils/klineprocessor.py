from multiprocessing import Manager

from indicators import Indicators
from subprocesses import SubProcess

from predictiondata import Append


class KlineProcessor(object):

  def __init__(self, market, kldf):

    self.market = market
    self.df = kldf

  def ComputeIndicators(self):

    ns = Manager().Namespace()

    ns.df = self.df

    SubProcess.ComputeIndicators(self.market, ns)

    Indicators.Update(ns)

    self.df = ns.df

  def PredictionData(self):

    predictionData = Append.Sequence(self.df, [])

    return predictionData
