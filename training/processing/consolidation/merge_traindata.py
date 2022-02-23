#!/usr/bin/env python3

import sys
from os.path import realpath, dirname
current = dirname(realpath(__file__))
parent = dirname(dirname(dirname(current)))
sys.path.append(parent)

import pandas as pd

from filemanager import listDir, verifyIfFileExists

from common.helpers import Helper, Stamp

from training.processing.consolidation.cmdopts import parseOptions

from config.training.headers import trainingDataHeaders
from config.training.directories import CSNIFF_TARGET_PATH, DATA_CONSOLIDATION_PATH


def exractQuoteAssets(folders):
  assets = []

  for folder in folders:
    market = folder.split(' ')[2]
    quoteAsset = Helper.GetQuoteAsset(market)
    quoteAsset not in assets and assets.append(quoteAsset)

  return assets


def main(split):

  folders = listDir(CSNIFF_TARGET_PATH)

  quoteAssets = exractQuoteAssets(folders) if split else list()

  if quoteAssets:

    for quoteAsset in quoteAssets:

      df = pd.DataFrame(columns = trainingDataHeaders)

      df_trail = pd.DataFrame(columns = trainingDataHeaders)

      for folder in folders:

        market = folder.split(' ')[2]

        path = CSNIFF_TARGET_PATH + '/' + folder

        if Helper.GetQuoteAsset(market) == quoteAsset:

          if verifyIfFileExists('tdata', path):

            loadedDf = pd.read_csv(path + '/' + 'tdata').drop('Unnamed: 0', axis=1)

            df = pd.concat([df, loadedDf], sort=False)

          if verifyIfFileExists('ttrail', path):

            loadedDf = pd.read_csv(path + '/' + 'ttrail').drop('Unnamed: 0', axis=1)

            df_trail = pd.concat([df_trail, loadedDf], sort=False)

      df.to_csv(DATA_CONSOLIDATION_PATH + '/' + quoteAsset + '_' + Stamp.CurrentISO())

      df_trail.to_csv(DATA_CONSOLIDATION_PATH + '/' + quoteAsset + '_TRAIL_'+ Stamp.CurrentISO())

      print('Splitted data saved')

  else:

    df = pd.DataFrame(columns = trainingDataHeaders)

    df_trail = pd.DataFrame(columns = trainingDataHeaders)

    for folder in folders:

      path = CSNIFF_TARGET_PATH + '/' + folder

      if verifyIfFileExists('tdata', path):

        loadedDf = pd.read_csv(path + '/' + 'tdata').drop('Unnamed: 0', axis=1)

        df = pd.concat([df, loadedDf], sort=False)

      if verifyIfFileExists('ttrail', path):

        loadedDf = pd.read_csv(path + '/' + 'ttrail').drop('Unnamed: 0', axis=1)

        df_trail = pd.concat([df_trail, loadedDf], sort=False)

    df.to_csv(DATA_CONSOLIDATION_PATH + '/' + 'ALL' + '_' + Stamp.CurrentISO())

    df_trail.to_csv(DATA_CONSOLIDATION_PATH + '/' + 'ALL' + '_TRAIL_'+ Stamp.CurrentISO())

    print('All data saved')


if __name__ == "__main__":

  opts = parseOptions(sys.argv[1:])

  main(opts['split'])
