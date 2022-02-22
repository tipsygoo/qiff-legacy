import sys
import pandas as pd

from getopt import getopt
from random import randint

from binaryfiles import readBinary

# from common.helpers import Helper
from unpackfunctions import Unpack

from filemanager import listDir, JsonFile

from training_tool_backtest_backtestClass import BacktestData

from config.training.headers import tradePointsHeaders

from config.training.trade import PROFIT_MARGIN
from config.training.trade import DYNAMIC_TRAIL_STOP_MARGIN, STOP_LOSS_MARGIN, DRAG_BACK_MARGIN

from config.training.backtest import TRADE_MODEL, TRAIL_MODEL
from config.training.backtest import AMOUNT_OF_TEST_FOLDERS, RANDOM_FOLDER_LOWER_INDEX

from config.exchange.binance import TRADING_FEE

from config.training.indicators import TRAINING_INTERVALS
from config.training.directories import CSNIFF_TARGET_PATH, BACKTEST_MODEL_PATH

model = readBinary(BACKTEST_MODEL_PATH, TRADE_MODEL)

trailModel = readBinary(BACKTEST_MODEL_PATH, TRAIL_MODEL)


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

  target = price * (1 + PROFIT_MARGIN + 2 * TRADING_FEE)
  stopLoss = price * (1 - STOP_LOSS_MARGIN + 2 * TRADING_FEE)
  dragBack = stopLoss * (1 - DRAG_BACK_MARGIN)

  return target, stopLoss, dragBack

def reSizeRegister(register):

  if register >= len(DYNAMIC_TRAIL_STOP_MARGIN):

    register = len(DYNAMIC_TRAIL_STOP_MARGIN) - 1

  return register

def trailParams(reachedTarget, basePrice, register):

  newTarget = reachedTarget * (1 + PROFIT_MARGIN)

  price = reachedTarget * (1 + 2 * PROFIT_MARGIN)

  stopLimit = basePrice * (1 + DYNAMIC_TRAIL_STOP_MARGIN[reSizeRegister(register)])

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

  # folders = ExploreDirectory.GetFiles(CSNIFF_TARGET_PATH)
  folders = listDir(CSNIFF_TARGET_PATH)

  if folders:

    size = checkAmountOfFoldersSize(AMOUNT_OF_TEST_FOLDERS, folders)

    testFoldersIdxs = listOfRandomNumbers(size, RANDOM_FOLDER_LOWER_INDEX, len(folders) - 1)

  # if folders:

    for idx in testFoldersIdxs:

      folder = folders[idx]

      klines = {}

      market = marketFromFolder(folder)

      fileName = market + '.json'

      completePath = CSNIFF_TARGET_PATH + '/' + folder

      jsonData = JsonFile.Load(fileName, completePath)

      for interval in TRAINING_INTERVALS:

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
