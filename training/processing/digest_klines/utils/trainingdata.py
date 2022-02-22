import pandas as pd

from training.processing.digest_klines.utils.klineprocessor import KlineProcessor

from config.training.headers import reducedTrainingDataHeaders

from config.training.indicators import TRADE_INTERVAL
from config.training.trade import PROFIT_MARGIN, STOP_LOSS_MARGIN

from config.training.strategy import START_IDX_TO_COMPUTE_INDICATORS, PERCENT_TH_FOR_TRAILING


def profitPoints(df):

  profitPoints = df[df['Percent'] >= PROFIT_MARGIN * 100].drop_duplicates('Sell Point')
  profitPoints = profitPoints[profitPoints['Purchase Point'] != profitPoints['Sell Point']]
  profitPoints = profitPoints[profitPoints['Purchase Point'] >= START_IDX_TO_COMPUTE_INDICATORS]

  return profitPoints

def lossPoints(df):

  lossPoints = df[df['Percent'] < STOP_LOSS_MARGIN * -100]
  lossPoints = lossPoints[lossPoints['Purchase Point'] >= START_IDX_TO_COMPUTE_INDICATORS].drop_duplicates('Sell Point')

  return lossPoints


class TrainingData():

  def __init__(self, market, klines, intervals, tradePointsDf):

    self.market = market
    self.klines = klines
    self.intervals = intervals

    self.categories = ['trade', 'reject']

    self.filteredPoints = [profitPoints(tradePointsDf), lossPoints(tradePointsDf)]

  def GenerateTrainingData(self):

    trainingDf = pd.DataFrame(columns = reducedTrainingDataHeaders)

    for points, category in zip(self.filteredPoints, self.categories):

      if not points.empty:

        for i in range(points.shape[0]):

          trainingData = []

          closeTime = self.klines[TRADE_INTERVAL].loc[points.iloc[i]['Purchase Point']]['Close Time']

          for interval in self.intervals:

            if interval == TRADE_INTERVAL:

              kl = self.klines[interval]

              reducedDf = kl.loc[:points.iloc[i]['Purchase Point']]
              processor = KlineProcessor(self.market, reducedDf)
              processor.ComputeIndicators()
              trainingData += processor.PredictionData()

            else:

              kl = self.klines[interval]

              j = kl[(kl['Open Time'] <= closeTime) & (kl['Close Time'] >= closeTime)].index[0]

              reducedDf = kl.loc[:j]
              processor = KlineProcessor(self.market, reducedDf)
              processor.ComputeIndicators()
              trainingData += processor.PredictionData()

          if category == 'trade' and points.iloc[i]['Percent'] > PERCENT_TH_FOR_TRAILING:

            trainingData += ['trail']

          else:

            trainingData += [category]

          trainingDf.loc[trainingDf.shape[0]] = trainingData

    return trainingDf
