#!/usr/bin/env python3

import os, sys
current = os.path.dirname(os.path.realpath(__file__))
subDir = os.path.dirname(os.path.dirname(current))
parent = os.path.dirname(subDir)
sys.path.append(parent)

import pandas as pd

from filemanager import listDir, verifyIfFileExists, FolderHandling

from training.processing.digest_klines.utils.tradepoints import TradePoints
from training.processing.digest_klines.utils.trainingdata import TrainingData

from config.training.strategy import DIGEST_TRAIL_TYPE
from config.training.directories import CSNIFF_TARGET_PATH
from config.training.indicators import TRAINING_INTERVALS, TRADE_INTERVAL


def pathVerification(marketPath):

  for trailType in DIGEST_TRAIL_TYPE:  

    if not verifyIfFileExists(trailType, marketPath):

      FolderHandling.CreateNewFolder(trailType, marketPath)

def loadTrainingKlines(klinesPath):

  klines = {}

  for interval in TRAINING_INTERVALS:

    kl = 'kl' + interval

    try:

      klines[interval] = pd.read_csv(klinesPath + '/' + kl)

    except Exception as e:

      sys.exit(e + ' ' + klinesPath)

  return klines


def main():

  folders = listDir(CSNIFF_TARGET_PATH)

  for folder in folders[-3:]:

    print(folder)

    market = folder.split(' ')[2]

    marketPath = CSNIFF_TARGET_PATH + '/' + folder

    klines = loadTrainingKlines(marketPath)

    pathVerification(marketPath)

    for trailType in DIGEST_TRAIL_TYPE:

      digestedDataPath = marketPath + '/' + trailType

      if not verifyIfFileExists('tradepts', digestedDataPath):

        dynamicTrail = True if trailType == 'dtrail' else False

        print(dynamicTrail)

        tradepts = TradePoints.Discover(klines[TRADE_INTERVAL], dynamicTrail)
        traindata = TrainingData(market, klines, TRAINING_INTERVALS, tradepts).GenerateTrainingData()

        tradepts.to_csv(digestedDataPath + '/' + 'tradepts')
        traindata.to_csv(digestedDataPath + '/' + 'traindata')

      elif not verifyIfFileExists('traindata', digestedDataPath):

        tradepts = pd.read_csv(digestedDataPath + '/' + 'tradepts').drop('Unnamed: 0', axis=1)
        traindata = TrainingData(market, klines, TRAINING_INTERVALS, tradepts).GenerateTrainingData()

        traindata.to_csv(digestedDataPath + '/' + 'traindata')

if __name__ == "__main__":

  main()
