import sys
# import pickle
import pandas as pd

from getopt import getopt
from random import randint

from binaryfiles import readBinary

from helpers import Helper
from unpackfunctions import Unpack

# from fileexplorer import ExploreDirectory, Load
from filemanagement import listDir, JsonFile

from ktheaders import tradePointsHeaders

from training_backtestingClass import BacktestData

from training_config import trainingIntervals
from training_config import targetPath, modelPath
from training_config import modelName, trailModelName
from training_config import amountOfTestFolders, randomFolderLowerIndex

from config import tradingFee, profitMargin
from config import trailStopMargin, stopLossMargin, dragBackMargin


# model = pickle.load(open(modelPath + '/' + modelName, 'rb'))

# trailModel = pickle.load(open(modelPath + '/' + trailModelName, 'rb'))

model = readBinary(modelPath, modelName)

trailModel = readBinary(modelPath, trailModelName)


def extractArguments(argv):

  try:

    opts, args = getopt(argv, 'hte', ['help','trail','expire'])

  except:

    print('backtesting.py [-h | --help][-t | --trail][-e | --expire]')

    sys.exit(2)

  return opts, args

def validateScriptArguments(opts, args):

  trailing = False

  stopLoss = True

  for opt, arg in opts:

    if opt == '-h' or opt == '--help':

      print('backtesting.py [-h | --help][-t | --trail][-e | --expire]')
      print('-h Print this help')
      print('-t Test with trail prediction')
      print('-e Do not close trade when reaching stop loss, let it expire')

      sys.exit(2)

    if opt == '-t' or opt == '--trail':

      trailing = True

    if opt == '-e' or opt == 'expire':

      stopLoss = False

  return trailing, stopLoss

def sellParams(price):

  target = price * (1 + profitMargin + 2 * tradingFee)
  stopLoss = price * (1 - stopLossMargin + 2 * tradingFee)
  dragBack = stopLoss * (1 - dragBackMargin)

  return target, stopLoss, dragBack

def reSizeRegister(register):

  if register >= len(trailStopMargin):

    register = len(trailStopMargin) - 1

  return register

def trailParams(reachedTarget, basePrice, register):

  newTarget = reachedTarget * (1 + profitMargin)

  price = reachedTarget * (1 + 2 * profitMargin)

  stopLimit = basePrice * (1 + trailStopMargin[reSizeRegister(register)])

  return newTarget, price, stopLimit, reachedTarget

def marketFromFolder(folder):

  return folder.split(' ')[2]

def marketInfoFromFolder(folder):

  market = marketFromFolder(folder)

  # quoteAsset = Helper.GetQuoteAsset(market)

  baseMarket = 'BTCUSDT'

  return market, baseMarket

def listOfRandomNumbers(size, a, b):

    random = []

    for n in range(size):

        number = randint(a, b)

        if number not in random:

            random.append(number)

        else: 

            n-=1

    return random

def checkAmountOfFoldersSize(amount, folders):

  if amount > len(folders) - 1:

    return len(folders) - 1

  return amount

def testInstance():

  instances = {}

  # folders = ExploreDirectory.GetFiles(targetPath)
  folders = listDir(targetPath)

  if folders:

    size = checkAmountOfFoldersSize(amountOfTestFolders, folders)

    testFoldersIdxs = listOfRandomNumbers(size, randomFolderLowerIndex, len(folders) - 1)

  # if folders:

    for idx in testFoldersIdxs:

      folder = folders[idx]

      klines = {}

      market = marketFromFolder(folder)

      fileName = market + '.json'

      completePath = targetPath + '/' + folder

      jsonData = JsonFile.Load(fileName, completePath)

      for interval in trainingIntervals:

        ds = 'kl' + interval

        klines[interval] = pd.read_csv(completePath + '/' + ds)

      instances[folder] = { 
        'csniff' : jsonData,
        'klines' : klines
      }

  return instances if instances else sys.exit('No test instances found')

def modelTesting(normalizeData, predictTrail):

  results = []

  for row in range(normalizeData.shape[0]):

    data = normalizeData.iloc[row].values.tolist()

    testPoint = int(data[-1])

    del data[-1:]

    prediction = model.predict([data])[0]

    if prediction == 'trade' and predictTrail:

      prediction = trailModel.predict([data])[0]

    results.append([testPoint, prediction])

  return results

def tradePerformance(df, kl, testPoint, allowStopLoss = True, trailing = False):

  price = kl.iloc[testPoint]['Open Price']

  target, stopLoss, dragBack = sellParams(price)

  previousTarget = target

  trail = 0

  for idx, row in kl.iterrows():

    if idx >= testPoint:

      if row['High Price'] >= target:

        if not trailing:

          sellPrice = row['High Price']

          percent = 100 * (sellPrice/price - 1)

          df.loc[df.shape[0]] = [testPoint, price, idx, sellPrice, trail, 'target', percent]

          break

        if not trail:

          target, limitPrice, stopLoss, previousTarget = trailParams(target, price, trail)

        else:

          target, limitPrice, stopLoss, previousTarget = trailParams(target, previousTarget, trail)

        trail += 1

        if row['High Price'] >= limitPrice:

          sellPrice = row['High Price']

          percent = 100 * (sellPrice/price - 1)

          df.loc[df.shape[0]] = [testPoint, price, idx, sellPrice, trail, 'limitPrice', percent]

          break

        elif row['Low Price'] <= stopLoss:

          sellPrice = row['Low Price']

          percent = 100 * (sellPrice/price - 1)

          df.loc[df.shape[0]] = [testPoint, price, idx, sellPrice, trail, 'stopLimit', percent]

          break

      elif row['Low Price'] <= stopLoss:

        sellPrice = row['Low Price']

        percent = 100 * (sellPrice/price - 1)

        if allowStopLoss:

          if trail:

            df.loc[df.shape[0]] = [testPoint, price, idx, sellPrice, trail, 'stopLimit', percent]

          else:

            df.loc[df.shape[0]] = [testPoint, price, idx, sellPrice, trail, 'loss', percent]

          break

        elif idx == kl.shape[0] - 1:

          df.loc[df.shape[0]] = [testPoint, price, idx, sellPrice, trail, 'expired', percent]

          break

  return df

def tradeAnalysis(klines, results, allowStopLoss):

  df = pd.DataFrame(columns = tradePointsHeaders)

  interval = '3m'

  kl = klines[interval]

  if results:

    for result in results:

      testPoint, prediction = Unpack.Tuple(result)

      if prediction == 'trade':

        df = tradePerformance(df, kl, testPoint, allowStopLoss, False)

      elif prediction == 'trail':

        df = tradePerformance(df, kl, testPoint, allowStopLoss, True)

  return df

def main(argv):

  opts, args = extractArguments(argv)

  predictTrail, allowStopLoss = validateScriptArguments(opts, args)

  instances = testInstance()

  for folder in instances:

    print(folder)

    market, baseMarket = marketInfoFromFolder(folder)

    backtest = BacktestData(folder, market, baseMarket)

    predictionData = backtest.PredictionData()

    results = modelTesting(predictionData, predictTrail)

    tradePerformanceDF = tradeAnalysis(instances[folder]['klines'], results, allowStopLoss)

    if not tradePerformanceDF.empty:

      print(tradePerformanceDF)

if __name__ == "__main__":

  main(sys.argv[1:])
