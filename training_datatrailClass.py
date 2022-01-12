import os
import json

import pandas as pd

from training_predictiondata import Append

from ktheaders import trainingDataHeaders

from training_config import csniffTargetFolder


def lossPoints(digest):
    
  LPs = digest[digest['Type'] == 'loss']
  
  LPs = LPs[LPs['Percent'] <= -3]
  
  LPs = LPs[LPs['Purchase Point'] >= 100].drop_duplicates('Sell Point')
  
  return LPs

def tradingPoints(digest):
    
  TPs = digest[digest['Percent'] >= digest.quantile(0.98)['Percent']].drop_duplicates('Sell Point')

  TPs = TPs[TPs['Purchase Point'] != TPs['Sell Point']]

  TPs = TPs[TPs['Purchase Point'] >= 100]
  
  return TPs

class TrainingTrail(object):
    
  def __init__(self, directory, market, baseMarket):
      
    self.directory = directory
    self.market = market
    self.baseMarket = baseMarket
    
    self.df3m  = pd.read_csv(csniffTargetFolder + '/' + directory + '/' + 'kl3m').drop('Unnamed: 0', axis=1)
    self.df5m  = pd.read_csv(csniffTargetFolder + '/' + directory + '/' + 'kl5m').drop('Unnamed: 0', axis=1)
    self.df15m = pd.read_csv(csniffTargetFolder + '/' + directory + '/' + 'kl15m').drop('Unnamed: 0', axis=1)

    digest = pd.read_csv(csniffTargetFolder + '/' + directory + '/' + 'digest').drop('Unnamed: 0', axis=1)

    self.TPs = tradingPoints(digest)
      
  def SaveTrainingData(self):
      
    trainingData = []
    
    trainingDF = pd.DataFrame(columns = trainingDataHeaders)

    if not self.TPs.empty:

      for n in range(self.TPs.shape[0]):

        ## Trade interval
        df = self.df3m.loc[:self.TPs.iloc[n]['Purchase Point']]        
        trainingData += Append.IntervalIndicators(self.market, df, '3m')

        ## Upper intervals
        closeTime = self.df3m.loc[self.TPs.iloc[n]['Purchase Point']]['Close Time']

        filter5 = self.df5m[self.df5m['Open Time'] <= closeTime]
        filter5 = filter5[filter5['Close Time'] >= closeTime]
        P5m = filter5.index[0]

        df = self.df5m.loc[:P5m]
        trainingData += Append.IntervalIndicators(self.market, df, '5m')

        filter15 = self.df15m[self.df15m['Open Time'] <= closeTime]
        filter15 = filter15[filter15['Close Time'] >= closeTime]
        P15m = filter15.index[0]

        df = self.df15m.loc[:P15m]
        trainingData += Append.IntervalIndicators(self.market, df, '15m')

        ## Base indicator
        completePath = csniffTargetFolder + '/' + self.directory
        trainingData += Append.BaseIndicators(completePath, self.market, self.baseMarket)

        if self.TPs.iloc[n]['Percent'] > 3.5:           # 3.5 ttrail   #4.2 ttrail2 [dynamic trail]

          trainingData.append('trail')

        else:

          trainingData.append('trade')

        idx = trainingDF.shape[0]

        trainingDF.loc[idx] = trainingData

        trainingData = []

    trainingDF.to_csv(csniffTargetFolder + '/' + self.directory + '/' + 'ttrail')
