#!/usr/bin/env python3

import sys
from os.path import dirname, realpath, basename
current = dirname(realpath(__file__))
parent = dirname(dirname(current))
sys.path.append(parent)

import pandas as pd
from datetime import datetime as dt

from common.formatting import Text
from common.helper import extractQuoteAsset, extractBaseAsset

from datamining.digest.utils import window
from datamining.digest.utils.fs import featuresExist, loadTradepointsFeatures, featuresFolderVerification
from datamining.digest.utils.fs import createMergedDataFolder

from datamining.digest.utils.cliopts import parseMerge

from config.system.datetime import ISO_STRING

from config.datamining.assets import QUOTE_ASSETS
from config.datamining.digest import TRADEPOINT_CLASS, MERGE_FILES

from config.datamining.features import ALT_STD_METRICS, ALT_MEAN_METRICS
from config.datamining.features import PRICE_INDI, INDEX_INDI, CYCLIC_INDI, PATTERNS
from config.datamining.features import TRAIL_TIMES, TRAIL_PRICE, TRAIL_INDEX, TRAIL_CYCLIC

from config.datamining.directories import MINING_DATA_PATH, MERGED_INFO_FOLDER

storagePath = MINING_DATA_PATH + '/' + MERGED_INFO_FOLDER


def trailsHeaders():
    """
    Creates a list with the names of the columns to use for trails merged data.
    Iterates over trail features and appends the -t to each feature's name to create all
    needed names.

    Returns
    ----------
        list
    """
    for fea in TRAIL_PRICE.values():
        headers = [fea + '-' + str(i) for i in range(TRAIL_TIMES + 1)]
    for fea in TRAIL_INDEX.values():
        headers += [fea + '-' + str(i) for i in range(TRAIL_TIMES + 1)]
    for fea in TRAIL_CYCLIC.values():
        headers += [fea + '-' + str(i) for i in range(TRAIL_TIMES + 1)]

    headers += ['type', 'class']

    return headers

def featuresHeaders():
    """
    Creates a list with the names and order of the columns to use for features merged data

    Returns
    ----------
        list
    """
    headers = list(PRICE_INDI.values())
    headers += list(INDEX_INDI.values())
    headers += list(CYCLIC_INDI.values())
    headers += list(ALT_STD_METRICS.values())
    headers += list(ALT_MEAN_METRICS.values())
    headers += PATTERNS
    headers += ['class']

    return headers

def initEmptyDataFrames():
    """
    Initialize empty dataframes which will contain all merged information
    with columns names.

    Returns
    ----------
        (pandas DataFrame, pandas DataFrame, pandas DataFrame): Empty dataframes with columns names
    """
    tradepoints = ['base', 'quote', 'in', 'out', '%', 'ptn', 'type', 'class']
    features = featuresHeaders()
    trails = trailsHeaders()

    return (pd.DataFrame(columns=tradepoints), pd.DataFrame(columns=features), pd.DataFrame(columns=trails))

def main():
    """
    Iterates over windows and markets, reads features information and merge information into
    a single dataframe, one for features, one for tradepoints and for trailback data.
    Then dumps dataframes in the corresponding storage location.
    """
    start = dt.now()
    tradepoints, features, trails = initEmptyDataFrames()

    windows = window.listAll()
    for win in windows:
        markets = window.markets(win)

        for mkt in markets:
            if featuresFolderVerification(win, mkt) and featuresExist(win, mkt):
                print('merging {} in {}'.format(mkt, win))
                df = {clss:'' for clss in TRADEPOINT_CLASS}

                for clss in TRADEPOINT_CLASS:
                    df[clss] = loadTradepointsFeatures(win, mkt, clss)

                for clss in TRADEPOINT_CLASS:
                    if not df[clss].empty:
                        mask = df[clss].columns.isin(tradepoints.columns)
                        cols = df[clss].columns.values[mask]
                        temp = df[clss].loc[:][cols].copy()
                        temp['base'] = extractBaseAsset(mkt, QUOTE_ASSETS)
                        temp['quote'] = extractQuoteAsset(mkt, QUOTE_ASSETS)
                        tradepoints = pd.concat([tradepoints, temp], ignore_index=True)

                        temp = df[clss][features.columns].copy()
                        features = pd.concat([features, temp], ignore_index=True)

                        mask = df[clss].columns.isin(trails.columns)
                        cols = df[clss].columns.values[mask]
                        temp = df[clss].loc[:][cols].copy()
                        trails = pd.concat([trails, temp], ignore_index=True)

    destFolder = dt.now().strftime(ISO_STRING)
    if not createMergedDataFolder(destFolder):
        sys.exit('Destination folder not created')

    tradepoints.to_csv(storagePath + '/' + destFolder + '/' + MERGE_FILES['points'], index=False)
    features.to_csv(storagePath + '/' + destFolder + '/' + MERGE_FILES['trade'], index=False)
    trails.to_csv(storagePath + '/' + destFolder + '/' + MERGE_FILES['trail'], index=False)

    print(features.head())
    print('---------------')
    print(features.tail(), '\n')

    print(Text.PURPLE + 'Elapsed time: {}sec'.format((dt.now()-start).seconds) + Text.END)

if __name__ == "__main__":
    opts = parseMerge(sys.argv[1:], basename(__file__))

    main()
