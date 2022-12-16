#!/usr/bin/env python3

import sys
from os.path import dirname, realpath
current = dirname(realpath(__file__))
parent = dirname(dirname(current))
sys.path.append(parent)

from common.helper import safeDivision

from datamining.digest.utils import window
from datamining.digest.utils.fs import tradepointsExist, featuresExist
from datamining.digest.utils.fs import dataFolderVerification, featuresFolderVerification


def report(counters):
    """
    Print summary

    Parameters
    ----------
        counters (dict): Counters
    """
    print('---------------\n')
    print('Totals')
    print('Windows: ', counters['windows'])
    print('Markets: ', counters['markets'])
    print('Tradepoints', counters['tradepoints'])
    print('Features', counters['features'], '\n')

    tp = safeDivision(counters['tradepoints'], counters['markets'])
    ft = safeDivision(counters['features'], counters['markets'])

    print('Processed')
    print('Tradepoints: ', str(round(tp*100, 2)) + '%')
    print('Features: ', str(round(ft*100, 2)) + '%')
    print('\n')

def main():
    """
    Iterates over windows then markets and counts markets that have been processed
    """
    print('Incomplete folders:')
    windows = window.listAll()
    counters = {'windows': 0, 'markets':0, 'tradepoints': 0, 'features': 0}

    for win in windows:
        counters['windows']+=1

        markets = window.markets(win)
        for mkt in markets:
            counters['markets']+=1

            if dataFolderVerification(win, mkt) and tradepointsExist(win, mkt):
                counters['tradepoints']+=1
            if featuresFolderVerification(win, mkt) and featuresExist(win, mkt):
                counters['features']+=1

    report(counters)

if __name__ == "__main__":

    main()
