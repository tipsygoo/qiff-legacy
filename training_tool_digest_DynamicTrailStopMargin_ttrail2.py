import sys

import pandas as pd

# from common.helpers import Helper

from filemanager import listDir, JsonFile

from training_tool_digest_dataClass import TrainingData
from training_tool_digest_datatrailClass import TrainingTrail

from config.training.headers import tradePointsHeaders

from config.training.trade import PROFIT_MARGIN
from config.training.trade import DYNAMIC_TRAIL_STOP_MARGIN, STOP_LOSS_MARGIN, DRAG_BACK_MARGIN

from config.exchange.binance import TRADING_FEE

from config.training.indicators import TRAINING_INTERVALS
from config.training.directories import CSNIFF_TARGET_PATH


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

def ttrailDoesntExist(path, folder):

  completePath = path + '/' + folder

  files = listDir(completePath)

  return not 'ttrail2' in files

def tdataDoesntExist(path, folder):

  completePath = path + '/' + folder

  files = listDir(completePath)

  return not 'tdata' in files

def digestDoesntExist(path, folder):

  completePath = path + '/' + folder

  files = listDir(completePath)

  return not 'digest' in files

def marketFromFolder(folder):

  return folder.split(' ')[2]

def marketInfoFromFolder(folder):

  market = marketFromFolder(folder)

  # quoteAsset = Helper.GetQuoteAsset(market)

  # if quoteAsset == 'BTC' or quoteAsset == 'USDT':
  #   baseMarket = 'BTCUSDT'
  # else:
  #   baseMarket = quoteAsset + 'USDT'

  baseMarket = 'BTCUSDT'

  return market, baseMarket

def initData():

  targets = {}

  folders = listDir(CSNIFF_TARGET_PATH)

  for folder in folders:

    if digestDoesntExist(CSNIFF_TARGET_PATH, folder):

      klines = {}

      market = marketFromFolder(folder)

      fileName = market + '.json'

      completePath = CSNIFF_TARGET_PATH + '/' + folder

      jsonData = JsonFile.Load(fileName, completePath)

      for interval in TRAINING_INTERVALS:

        ds = 'kl' + interval

        klines[interval] = pd.read_csv(completePath + '/' + ds)

      targets[folder] = { 
        'csniff' : jsonData,
        'klines' : klines
      }

    elif tdataDoesntExist(CSNIFF_TARGET_PATH, folder):

      market, baseMarket = marketInfoFromFolder(folder)

      tdata = TrainingData(folder, market, baseMarket)

      tdata.SaveTrainingData()

      print('tdata saved ' + folder)

    elif ttrailDoesntExist(CSNIFF_TARGET_PATH, folder):

      market, baseMarket = marketInfoFromFolder(folder)

      ttrail = TrainingTrail(folder, market, baseMarket)

      ttrail.SaveTrainingData()

      print('ttrail2 saved ' + folder)

  return targets if targets else sys.exit('No targets found')

def discoverPPs(klines):

  PPdf = pd.DataFrame(columns = tradePointsHeaders)

  interval = '3m'

  kl = klines[interval]

  for x in range(kl.shape[0] - 1):

    price = kl.iloc[x]['Open Price']

    target, stopLoss, dragBack = sellParams(price)

    previousTarget = target

    trail = 0

    for idx, row in kl.iterrows():

      if idx >= x:

        if row['High Price'] >= target:

          if not trail:

            target, limitPrice, stopLoss, previousTarget = trailParams(target, price, trail)

          else:

            target, limitPrice, stopLoss, previousTarget = trailParams(target, previousTarget, trail)

          trail += 1

          if row['High Price'] >= limitPrice:

            sellPrice = row['High Price']

            percent = 100 * (sellPrice/price - 1)

            PPdf.loc[PPdf.shape[0]] = [x, price, idx, sellPrice, trail, 'limitPrice', percent]

            break

          elif row['Low Price'] <= stopLoss:

            sellPrice = row['Low Price']

            percent = 100 * (sellPrice/price - 1)

            PPdf.loc[PPdf.shape[0]] = [x, price, idx, sellPrice, trail, 'stopLimit', percent]

            break

        elif row['Low Price'] <= stopLoss:

          sellPrice = row['Low Price']

          percent = 100 * (sellPrice/price - 1)

          if not trail:

            PPdf.loc[PPdf.shape[0]] = [x, price, idx, sellPrice, trail, 'loss', percent]

          else:

            PPdf.loc[PPdf.shape[0]] = [x, price, idx, sellPrice, trail, 'stopLimit', percent]

          break

  return PPdf

def main(arg):

  targets = initData()

  ## -- DEBUG
  print(len(targets))

  for folder in targets:

    ## -- DEBUG
    print(folder)

    PPdf = discoverPPs(targets[folder]['klines'])

    PPdf.to_csv(CSNIFF_TARGET_PATH + '/' + folder + '/' + 'digest')

    print('digest save ' + folder)

    market, baseMarket = marketInfoFromFolder(folder)

    tdata = TrainingData(folder, market, baseMarket)

    tdata.SaveTrainingData()

    print('tdata saved ' + folder)

    ttrail = TrainingTrail(folder, market, baseMarket)

    ttrail.SaveTrainingData()

    print('ttrail2 saved ' + folder)

if __name__ == "__main__":

  main(sys.argv[1:])
