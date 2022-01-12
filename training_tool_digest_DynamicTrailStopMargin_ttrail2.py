import sys

import pandas as pd

# from helpers import Helper

from training_dataClass import TrainingData
from training_datatrailClass import TrainingTrail

# from fileexplorer import ExploreDirectory #, Load
from filemanagement import listDir, JsonFile

from ktheaders import tradePointsHeaders

from config import tradingFee, profitMargin
from config import trailStopMargin, stopLossMargin, dragBackMargin

from training_config import targetPath, trainingIntervals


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

def ttrailDoesntExist(path, folder):

  completePath = path + '/' + folder

  # files = ExploreDirectory.GetFiles(completePath)
  files = listDir(completePath)

  return not 'ttrail2' in files

def tdataDoesntExist(path, folder):

  completePath = path + '/' + folder

  # files = ExploreDirectory.GetFiles(completePath)
  files = listDir(completePath)

  return not 'tdata' in files

def digestDoesntExist(path, folder):

  completePath = path + '/' + folder

  # files = ExploreDirectory.GetFiles(completePath)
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

  # folders = ExploreDirectory.GetFiles(targetPath)
  folders = listDir(targetPath)

  for folder in folders:

    if digestDoesntExist(targetPath, folder):

      klines = {}

      market = marketFromFolder(folder)
      
      fileName = market + '.json'

      completePath = targetPath + '/' + folder

      jsonData = JsonFile.Load(fileName, completePath)

      for interval in trainingIntervals:

        ds = 'kl' + interval

        klines[interval] = pd.read_csv(completePath + '/' + ds)

      targets[folder] = { 
        'csniff' : jsonData,
        'klines' : klines
      }

    elif tdataDoesntExist(targetPath, folder):

      market, baseMarket = marketInfoFromFolder(folder)

      tdata = TrainingData(folder, market, baseMarket)

      tdata.SaveTrainingData()

      print('tdata saved ' + folder)

    elif ttrailDoesntExist(targetPath, folder):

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

    PPdf.to_csv(targetPath + '/' + folder + '/' + 'digest')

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
