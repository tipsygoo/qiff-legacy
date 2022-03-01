import os
import json

import pandas as pd

from random import randint

from klineconversionClass import KlineConvertion
from klineprocessor import KlineProcessor

# from training_predictiondata import Append

from config.datamining.headers import predictionHeaders

from config.datamining.directories import CSNIFF_TARGET_PATH
from config.datamining.backtest import AMOUNT_OF_TEST_POINTS, RANDOM_TEST_POINT_LOWER_INDEX


def listOfRandomNumbers(size, a, b):

  random = []

  for n in range(size):

    number = randint(a, b)

    if number not in random:

      random.append(number)

    else: 

      n-=1

  return random

def checkAmountOfTestPointsSize(amount, elements):

  if amount > elements - 1:

    return elements - 1

  return amount

class BacktestData(object):

  def __init__(self, directory, market, baseMarket):

    self.directory = directory
    self.market = market
    self.baseMarket = baseMarket

    self.df3m  = pd.read_csv(CSNIFF_TARGET_PATH + '/' + directory + '/' + 'kl3m').drop('Unnamed: 0', axis=1)

    klConverstionObject = KlineConvertion(self.df3m, '15min')
    self.df15m = klConverstionObject.Convert()

    ## __ DEBUG __
    # self.live_df15m = pd.read_csv(CSNIFF_TARGET_PATH + '/' + directory + '/' + 'kl15m').drop('Unnamed: 0', axis=1)

  def PredictionData(self):

    predictionData = []

    predictionDF = pd.DataFrame(columns = predictionHeaders) 

    size = checkAmountOfTestPointsSize(AMOUNT_OF_TEST_POINTS, self.df3m.shape[0])

    testPoints = listOfRandomNumbers(size, RANDOM_TEST_POINT_LOWER_INDEX, self.df3m.shape[0] - 1)

    for x in testPoints:

      ## Trade interval
      df = self.df3m.loc[:x]
      processor = KlineProcessor(self.market, df)
      processor.ComputeIndicators()
      predictionData += processor.PredictionData()
      # predictionData += Append.IntervalIndicators(self.market, df, '3m')

      ## Upper intervals
      closeTime = self.df3m.loc[x]['Close Time']

      filter15 = self.df15m[self.df15m['Open Time'] <= closeTime]
      filter15 = filter15[filter15['Close Time'] >= closeTime]
      P15m = filter15.index[0]

      # ## __ DEBUG __
      # lfilter15 = self.live_df15m[self.live_df15m['Open Time'] <= closeTime]
      # lfilter15 = lfilter15[lfilter15['Close Time'] >= closeTime]
      # lP15m = lfilter15.index[0]

      # ## __ DEBUG __
      # print('DEBUG 15M KLINES')
      # print('Converted:')
      # print(self.df15m[['Open Price', 'Close Price', 'Number Of Trades']].iloc[P15m])
      # print('Live:')
      # print(self.live_df15m[['Open Price', 'Close Price', 'Number Of Trades']].iloc[lP15m])

      df = self.df15m.loc[:P15m]
      processor = KlineProcessor(self.market, df)
      processor.ComputeIndicators()
      predictionData += processor.PredictionData()
      # predictionData += Append.IntervalIndicators(self.market, df, '15m')

      ## Base indicator
      # completePath = CSNIFF_TARGET_PATH + '/' + self.directory
      # predictionData += Append.BaseIndicators(completePath, self.market, self.baseMarket)

      ## Test Point
      predictionData.append(x)

      idx = predictionDF.shape[0]

      predictionDF.loc[idx] = predictionData

      predictionData = []

    return predictionDF
