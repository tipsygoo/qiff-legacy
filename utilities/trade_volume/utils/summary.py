import pandas as pd
from datetime import datetime as dt

from filesystem.interface import listDir
from filesystem.files_io import readJson

from common.helpers import Stamp, Helper

from sniffFunctions import Sniff
from snifforderFunctions import SniffOrderRead

from config.cft.directories import WRAPPED_SNIFF_PATH


def loadWrappedSniffData(folder):

  market = folder.split(' ')[2]

  filename = market + '.json'

  path =  WRAPPED_SNIFF_PATH + '/' + 'target' + '/' + folder

  sniffJson = readJson(path, filename)

  return sniffJson[market] if sniffJson else False

def dfDataTypes(df):

  df['Start Time'] = pd.to_datetime(df['Start Time'])
  df['Days'] = pd.to_numeric(df['Days'])
  df['Mins'] = pd.to_numeric(df['Mins'])
  df['Buy Price'] = pd.to_numeric(df['Buy Price'])
  df['Invested Amount'] = pd.to_numeric(df['Invested Amount'])
  df['Sell Price'] = pd.to_numeric(df['Sell Price'])
  df['Returned Amount'] = pd.to_numeric(df['Returned Amount'])
  df['End Time'] = pd.to_datetime(df['End Time'])

  return df


class GenerateSummary():

  def listFoldersWithTargetCategory():

    directory = WRAPPED_SNIFF_PATH + '/' + 'target'

    foldersWithTargetCategory = listDir(directory)

    return foldersWithTargetCategory

  def filterByDate(folders, daysToProcess):

    filteredFolders = []

    for idx, folder in enumerate(folders):

      deltaDays = (dt.strptime(folder.split(' ')[0], '%Y%m%d') - dt.now()).days

      if deltaDays >= -daysToProcess:

        filteredFolders.append(folders[idx])

    return filteredFolders

  def generateDf(folders):

    headers = ('Start Time', 'Base Asset', 'Quote Asset', 'Days', 'Mins', 'Buy Price', 'Invested Amount', 'Sell Price', 'Returned Amount', 'End Time')

    df = pd.DataFrame(columns = headers)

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

    df = dfDataTypes(df)

    return df
