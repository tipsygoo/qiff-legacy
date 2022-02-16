import sys
from getopt import getopt

import os
import json

import pandas as pd

from utilities.formatting import Text

from utilities.helpers import Stamp, DateTime, Helper

from filemanager import listDir

from sniffFunctions import Sniff
from snifforderFunctions import SniffOrderRead

from config.directories.cft import WRAPPED_SNIFF_PATH
from config.directories.tools import DF_ANALYSIS_PATH


quoteAssets = ['BTC', 'BNB', 'ETH', 'USDT', 'BUSD']

headers = ('Start Time', 'Base Asset', 'Quote Asset', 'Days', 'Mins', 'Buy Price', 'Invested Amount', 'Sell Price', 'Returned Amount', 'End Time')

df = pd.DataFrame(columns = headers)


def listFoldersWithTargetCategory():

  directory = WRAPPED_SNIFF_PATH + '/' + 'target'

  foldersWithTargetCategory = listDir(directory)

  return foldersWithTargetCategory

def filterByDate(folders, daysToProcess):

  filteredFolders = []

  for idx, folder in enumerate(folders):

    deltaDays = DateTime.DeltaDaysFromNowISO(folder.split(' ')[0])

    if deltaDays >= -daysToProcess:

      filteredFolders.append(folders[idx])

  return filteredFolders

def readTargetWrappedSniffFile(folder, fileName):

  path = os.getcwd() + '/' + WRAPPED_SNIFF_PATH + '/' + 'target' + '/' + folder + '/'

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

def main(daysToProcess):

  allFolders = listFoldersWithTargetCategory()

  filteredFolders = filterByDate(allFolders, daysToProcess)

  summarizedDf = generateDf(filteredFolders)

  fileName = str(daysToProcess) + 'days_targetCompletedSummary_' + Stamp.CurrentISO().replace(' ', '_')

  summarizedDf.to_csv(DF_ANALYSIS_PATH + '/' + fileName + '.csv')


def extractArguments(argv):

  try:

    opts, args = getopt(argv, 'hd:v', ['help','days='])

  except Exception as e:

    sys.exit('[-h | --help][-d <days to process> | --days=<days to process>]')

  return opts

def evaluateOptions(opts):

  if not opts:

    sys.exit('Amount of days to process is missing [-d <days to process> | --days=<days to process>]')

  elif opts[0][0] == '-h' or opts[0][0] == '--help':

    sys.exit('[-h | --help][-d <days to process> | --days=<days to process>]')

  elif opts[0][0] == '-d' or opts[0][0] == '--days':

    try:

      days = int(opts[0][1])

      return days

    except:

      sys.exit('Amount of days to process has to be an integer')


if __name__ == '__main__':

  opts = extractArguments(sys.argv[1:])

  daysToProcess = evaluateOptions(opts)

  main(daysToProcess)

