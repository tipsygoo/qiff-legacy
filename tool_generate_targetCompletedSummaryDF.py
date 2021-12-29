import os
import json

import pandas as pd

from text import Text

from helpers import Stamp, DateTime, Helper

from binaryfiles import saveBinary

from sniffFunctions import Sniff
from snifforderFunctions import SniffOrderRead

from config import wrappedSniffFolder


daysToProcess = 30

analysisDirectory = 'tools/analysis/dfs'

quoteAssets = ['BTC', 'BNB', 'ETH', 'USDT', 'BUSD']

headers = ('Start Time', 'Base Asset', 'Quote Asset', 'Days', 'Mins', 'Buy Price', 'Invested Amount', 'Sell Price', 'Returned Amount', 'End Time')

df = pd.DataFrame(columns = headers)


# def getQuoteAsset(market):
  
#   for quoteAsset in quoteAssets :
      
#     idx = len(quoteAsset)

#     if market[-idx:] == quoteAsset: 
      
#       return quoteAsset
  
#   return False

# def getBaseAsset(market):

#   for quoteAsset in quoteAssets:
    
#     idx = len(quoteAsset)

#     if market[-idx:] == quoteAsset:
      
#       return market[:-idx]
  
#   return False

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

def generateDf(folders):

  for idx, folder in enumerate(folders):

    data = loadWrappedSniffData(folder)

    quoteAsset = Helper.GetQuoteAsset(folder.split(' ')[2])
    baseAsset = Helper.GetBaseAsset(folder.split(' ')[2])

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

  return df


def main():

  allFolders = listFoldersWithTargetCategory()

  filteredFolders = filterByDate(allFolders)

  summarizedDf = generateDf(filteredFolders)

  fileName = str(daysToProcess) + 'days_targetCompletedSummary_' + Stamp.ToISO().replace(' ', '_')

  saveBinary(summarizedDf, analysisDirectory, fileName)


if __name__ == '__main__':

  main()
