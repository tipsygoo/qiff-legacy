import sys
import pandas as pd

from getopt import getopt

from utilities.helpers import Helper, Stamp
from filemanager import listDir

from training_ktheaders import trainingDataHeaders

from training_config import csniffTargetFolder, dataConsolidationPath


def extractArguments(argv):

  try:

    opts, args = getopt(argv, 'hs', ['help','split'])

  except:

    print('trainingdataconsolidation.py [-h | --help][-s | --split]')

    sys.exit(2)

  return opts, args

def validateScriptArguments(opts, args):

  split = False

  for opt, arg in opts:

    if opt == '-h' or opt == '--help':

      print('trainingdataconsolidation.py [-h | --help][-s | --split]')
      print('-h Print this help')
      print('-s Split data in dataframes per quote asset. All data in one dataframe otherwise')

      sys.exit()

    if opt == '-s' or opt == '--split':

      split = True

  return split

def ttrailDoesntExist(path, folder):

  completePath = path + '/' + folder

  files = listDir(completePath)

  return not 'ttrail' in files

def tdataDoesntExist(path, folder):

  completePath = path + '/' + folder

  files = listDir(completePath)

  return not 'tdata' in files

def marketFromFolder(folder):

  return folder.split(' ')[2]

def exractQuoteAssets(folders):

  assetList = []

  for folder in folders:

    market = marketFromFolder(folder)

    qAsset = Helper.GetQuoteAsset(market)

    if qAsset not in assetList: assetList.append(qAsset)

  return assetList

def main(argv):

  opts, args = extractArguments(argv)

  split = validateScriptArguments(opts, args)

  folders = listDir(csniffTargetFolder)

  if folders:

    quoteAssets = exractQuoteAssets(folders) if split else list()

  # if folders:

    if quoteAssets:

      for quoteAsset in quoteAssets:

        df = pd.DataFrame(columns = trainingDataHeaders)

        df_trail = pd.DataFrame(columns = trainingDataHeaders)

        for folder in folders:

          market = marketFromFolder(folder)

          path = csniffTargetFolder + '/' + folder

          if Helper.GetQuoteAsset(market) == quoteAsset:

            if not tdataDoesntExist(csniffTargetFolder, folder):

              loadedDf = pd.read_csv(path + '/' + 'tdata').drop('Unnamed: 0', axis=1)

              df = pd.concat([df, loadedDf], sort=False)

            if not ttrailDoesntExist(csniffTargetFolder, folder):

              loadedDf = pd.read_csv(path + '/' + 'ttrail').drop('Unnamed: 0', axis=1)

              df_trail = pd.concat([df_trail, loadedDf], sort=False)

        df.to_csv(dataConsolidationPath + '/' + quoteAsset + '_' + Stamp.CurrentISO())

        df_trail.to_csv(dataConsolidationPath + '/' + quoteAsset + '_TRAIL_'+ Stamp.CurrentISO())

        print('Splitted data saved')

    else:

      df = pd.DataFrame(columns = trainingDataHeaders)

      df_trail = pd.DataFrame(columns = trainingDataHeaders)

      for folder in folders:

        path = csniffTargetFolder + '/' + folder

        if not tdataDoesntExist(csniffTargetFolder, folder):

          loadedDf = pd.read_csv(path + '/' + 'tdata').drop('Unnamed: 0', axis=1)

          df = pd.concat([df, loadedDf], sort=False)

        if not ttrailDoesntExist(csniffTargetFolder, folder):

          loadedDf = pd.read_csv(path + '/' + 'ttrail').drop('Unnamed: 0', axis=1)

          df_trail = pd.concat([df_trail, loadedDf], sort=False)

      df.to_csv(dataConsolidationPath + '/' + 'ALL' + '_' + Stamp.CurrentISO())

      df_trail.to_csv(dataConsolidationPath + '/' + 'ALL' + '_TRAIL_'+ Stamp.CurrentISO())

      print('All data saved')

if __name__ == "__main__":

  main(sys.argv[1:])
