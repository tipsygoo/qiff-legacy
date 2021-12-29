import os
import json

import pandas as pd

from text import Text

from helpers import Stamp, DateTime

from binaryfiles import saveBinary

# from normalization import Normalize

from sniffFunctions import Sniff
# from sniffintervalFunctions import SniffIntervalRead
from snifforderFunctions import SniffOrderRead

from config import wrappedSniffFolder


daysToProcess = 30
lwInt = '3m'
mdInt = '15m'

analysisDirectory = 'tools/analysis/dfs'

quoteAssets = ['BTC', 'BNB', 'ETH', 'USDT', 'BUSD']

headers = ('Start Time', 'Base Asset', 'Quote Asset', 'Days', 'Mins', 'Buy Price', 'Invested Amount', 'Sell Price', 'Returned Amount', 'End Time',
          'Avg Change', 'Change')
          # ,
          # 'lwIntMax', 'lwIntMin', 'lwIntEMARef', 'lwIntEMASup High', 'lwIntEMASup Low',
          # 'mdIntMax', 'mdIntMin', 'mdIntEMARef', 'mdIntEMASup High', 'mdIntEMASup Low',
          # "X' Low Interval BuyPrice", "X' Low Interval EMARef", "X' Low Interval EMASup High", "X' Low Interval EMASup Low",
          # "X' Mid Interval BuyPrice", "X' Mid Interval EMARef", "X' Mid Interval EMASup High", "X' Mid Interval EMASup Low")

df = pd.DataFrame(columns = headers)


def getQuoteAsset(market):
  
  for quoteAsset in quoteAssets :
      
    idx = len(quoteAsset)

    if market[-idx:] == quoteAsset: 
      
      return quoteAsset
  
  return False

def getBaseAsset(market):

  for quoteAsset in quoteAssets:
    
    idx = len(quoteAsset)

    if market[-idx:] == quoteAsset:
      
      return market[:-idx]
  
  return False

def listFoldersWithTargetCategory():

  foldersWithTargetCategory = os.listdir(wrappedSniffFolder + '/' + 'target')

  return foldersWithTargetCategory

def filterByDate(folders):

  filteredFolders = []

  for idx, folder in enumerate(folders):

    deltaDays = DateTime.DeltaDaysFromNowISO(folder.split(' ')[0])

    if deltaDays >= -daysToProcess:

      filteredFolders.append(folders[idx])

  return filteredFolders

def readTargetWrappedSniffFile(folder, fileName):

  path = os.getcwd() + '/' + wrappedSniffFolder + '/' + 'target' + '/' + folder + '/'

  try:
    
    with open(path + fileName) as f:

      jsonData = json.load(f)
    
    return jsonData

  except Exception as e:

    print(Text.RED + 'error: Could not open sniff file => ' + fileName + Text.END)
    print(Text.RED + 'error: ' + str(e) + Text.END)

    return False

def loadWrappedSniffData(folder):

  market = folder.split(' ')[2]

  fileName = market + '.json'

  sniffJson = readTargetWrappedSniffFile(folder, fileName)

  return sniffJson[market] if sniffJson else False

def analysisPerQuoteAsset(folders):

  for idx, folder in enumerate(folders):

    data = loadWrappedSniffData(folder)

    baseAsset = getBaseAsset(folder.split(' ')[2])
    quoteAsset = getQuoteAsset(folder.split(' ')[2])

    ##
    # Time when buy order was placed (executed)
    ##
    startTime = Stamp.ToDateTime(SniffOrderRead.BuyOrderExecutionTime(data))

    ##
    # Time when sniff was wrapped (finished)
    ##
    endTime = Stamp.ToDateTime(Sniff.ReadTimeFinished(data))

    duration = endTime - startTime

    days = duration.days
    minutes = int(duration.seconds / 60)

    buyPrice = SniffOrderRead.BuyOrderPrice(data)

    df.loc[idx, 'Start Time'] = startTime
    df.loc[idx, 'Base Asset'] = baseAsset
    df.loc[idx, 'Quote Asset'] = quoteAsset
    df.loc[idx, 'Days'] = days
    df.loc[idx, 'Mins'] = minutes
    df.loc[idx, 'Buy Price'] = buyPrice
    df.loc[idx, 'Invested Amount'] = Sniff.ReadSummaryInvestedAmount(data)
    df.loc[idx, 'Sell Price'] = SniffOrderRead.SellOrderPrice(data)
    df.loc[idx, 'Returned Amount'] = Sniff.ReadSummaryReturnedAmount(data)
    df.loc[idx, 'End Time'] = endTime
    df.loc[idx, 'Avg Change'] = Sniff.ReadAvgChange(data)
    df.loc[idx, 'Change'] = Sniff.ReadMarketChange(data)

    # lwIntMax, lwIntMin = SniffIntervalRead.MaxMin(data, lwInt)
    # (lwIntEMARefN, lwIntEMARefVal) = SniffIntervalRead.EMAReference(data, lwInt)
    # (lwIntEMASupHighN, lwIntEMASupHighVal), (lwIntEMASupLowN, lwIntEMASupLowVal) = SniffIntervalRead.EMASupport(data, lwInt)

    # df.loc[idx, 'lwIntMax'] = lwIntMax
    # df.loc[idx, 'lwIntMin'] = lwIntMin
    # df.loc[idx, 'lwIntEMARef'] = lwIntEMARefVal
    # df.loc[idx, 'lwIntEMASup High'] = lwIntEMASupHighVal
    # df.loc[idx, 'lwIntEMASup Low'] = lwIntEMASupLowVal

    # mdIntMax, mdIntMin = SniffIntervalRead.MaxMin(data, mdInt)
    # (mdIntEMARefN, mdIntEMARefVal) = SniffIntervalRead.EMAReference(data, mdInt)
    # (mdIntEMASupHighN, mdIntEMASupHighVal), (mdIntEMASupLowN, mdIntEMASupLowVal) = SniffIntervalRead.EMASupport(data, mdInt)
    
    # df.loc[idx, 'mdIntMax'] = mdIntMax
    # df.loc[idx, 'mdIntMin'] = mdIntMin
    # df.loc[idx, 'mdIntEMARef'] = mdIntEMARefVal
    # df.loc[idx, 'mdIntEMASup High'] = mdIntEMASupHighVal
    # df.loc[idx, 'mdIntEMASup Low'] = mdIntEMASupLowVal

    # normVal = Normalize.FeatureScaling(buyPrice, lwIntMin, lwIntMax)
    # df.loc[idx, "X' Low Interval BuyPrice"] = normVal if normVal >= 0 else -1

    # normVal = Normalize.FeatureScaling(lwIntEMARefVal, lwIntMin, lwIntMax)
    # df.loc[idx, "X' Low Interval EMARef"] = normVal if normVal >= 0 else -1

    # normVal = Normalize.FeatureScaling(lwIntEMASupHighVal, lwIntMin, lwIntMax)
    # df.loc[idx, "X' Low Interval EMASup High"] = normVal if normVal >= 0 else -1

    # normVal = Normalize.FeatureScaling(lwIntEMASupLowVal, lwIntMin, lwIntMax)
    # df.loc[idx, "X' Low Interval EMASup Low"] = normVal if normVal >= 0 else -1

    # normVal = Normalize.FeatureScaling(buyPrice, mdIntMin, mdIntMax)
    # df.loc[idx, "X' Mid Interval BuyPrice"] = normVal if normVal >= 0 else -1

    # normVal = Normalize.FeatureScaling(mdIntEMARefVal, mdIntMin, mdIntMax)
    # df.loc[idx, "X' Mid Interval EMARef"] = normVal if normVal >= 0 else -1

    # normVal = Normalize.FeatureScaling(mdIntEMASupHighVal, mdIntMin, mdIntMax)
    # df.loc[idx, "X' Mid Interval EMASup High"] = normVal if normVal >= 0 else -1

    # normVal = Normalize.FeatureScaling(mdIntEMASupLowVal, mdIntMin, mdIntMax)
    # df.loc[idx, "X' Mid Interval EMASup Low"] = normVal if normVal >=0 else -1

  return df


def main():

  allFolders = listFoldersWithTargetCategory()

  filteredFolders = filterByDate(allFolders)

  summarizedDf = analysisPerQuoteAsset(filteredFolders)

  fileName = str(daysToProcess) + 'days_targetCompletedSummary_' + Stamp.ToISO().replace(' ', '_')

  saveBinary(summarizedDf, analysisDirectory, fileName)


if __name__ == '__main__':

  main()
