#!/usr/bin/env python3

import sys
from os.path import dirname, realpath, basename
current = dirname(realpath(__file__))
parent = dirname(dirname(current))
sys.path.append(parent)

import random

from filesystem.io import readPickle

from datamining.digest.utils.cliopts import parseBacktest

from datamining.digest.utils import wmpairs, window, klines, normalize
from datamining.digest.utils import point_prediction, point_analysis

from config.datamining.digest import KLINT_FEATURES, TRADEPOINT_CLASS

from config.datamining.backtest import AMOUNT_OF_BACKTEST_MARKETS
from config.datamining.backtest import AMOUNT_OF_BACKTEST_POINTS, BACKTEST_LOWER_IDX, BACKTEST_UPPER_IDX_DIFF

from config.datamining.backtest import TRADE_MODEL_FEATURES, TRAIL_MODEL_FEATURES
from config.datamining.features import PRICE_INDI, INDEX_INDI, CYCLIC_INDI, PATTERNS

from config.datamining.directories import MINING_DATA_PATH, FITTED_MODELS
from config.datamining.backtest import MODEL_DUMP, TRADE_MODEL, TRAIL_MODEL

modelPath = MINING_DATA_PATH + '/' + FITTED_MODELS + '/' + MODEL_DUMP


def summary(counter):
    """
    Print backtest summary results

    Parameters
    ----------
        counter (dict): Pair of a category with a pair of counters [True, False]
    """
    print('\nBACKTEST SUMMARY')
    print('-' * 20)
    for cat, vals in counter.items():
        try:
            rate = vals[0]/(vals[0]+vals[1])
        except:
            rate = 0.00
        print(cat, vals, f'{rate:.2f}')

def main(opts):
    """
    Randomly choose a number of markets across different windows to test prediction models outputs
    for a range of testpoints until the amount of markets to test is reached.

    Parameters
    ----------
        opts (dict): Contains the cmd options set by user to run the script
    """
    trade = readPickle(modelPath, TRADE_MODEL)
    trail = readPickle(modelPath, TRAIL_MODEL)

    control = {}

    classes = TRADEPOINT_CLASS if not opts['buy-trail'] else TRADEPOINT_CLASS + ['trail']
    counter = {cat:[0, 0] for cat in classes} 

    for _ in range(AMOUNT_OF_BACKTEST_MARKETS):
        win, mkt = wmpairs.generateTestPair()

        while wmpairs.isPairAlreadyTested(control, win, mkt):
            win, mkt = wmpairs.generateTestPair()

        control = wmpairs.updateControl(control, win, mkt)

        kl = {}
        for interval in KLINT_FEATURES:
            storedKlines = window.listKlines(win, mkt)
            if 'kl'+interval in storedKlines:
                kl[interval] = window.loadKlines(win, mkt, interval)

        lInt = list(kl.keys())[0] ; hInt = list(kl.keys())[1]

        for interval in kl.keys():
            kl[interval]['Close Time'] = klines.timestampToDatetimeIndex(kl[interval]['Close Time'])

        kl[hInt]['Close Date'] = kl[hInt]['Close Time'].apply(lambda x: x.date())

        testPoints = random.sample(range(BACKTEST_LOWER_IDX, kl[lInt].shape[0]-BACKTEST_UPPER_IDX_DIFF), AMOUNT_OF_BACKTEST_POINTS)

        for pnt in testPoints:
            tempKl = kl[lInt].loc[:pnt].copy()
            tempKl = klines.classificationIndicators(tempKl)

            priceIndi = normalize.priceIndicators(tempKl, kl[hInt], [pnt])
            priceIndi = point_prediction.updateKeys(priceIndi, PRICE_INDI)

            indexIndi = normalize.indexIndicators(tempKl, [pnt])
            indexIndi = point_prediction.updateKeys(indexIndi, INDEX_INDI)

            cyclicIndi = normalize.cyclicIndicators(tempKl, [pnt])
            cyclicIndi = point_prediction.updateKeys(cyclicIndi, CYCLIC_INDI)

            patterns = normalize.patterns(tempKl, [pnt])
            patterns = point_prediction.updateKeys(patterns, PATTERNS)

            priceTrails = normalize.trailPrice(tempKl, kl[hInt], [pnt])
            priceTrails = point_prediction.updateKeys(priceTrails, PRICE_INDI)

            indexTrails = normalize.trailIndexIndicators(tempKl, [pnt])
            indexTrails = point_prediction.updateKeys(indexTrails, INDEX_INDI)

            cyclicTrails = normalize.trailCyclicIndicators(tempKl, [pnt])
            cyclicTrails = point_prediction.updateKeys(cyclicTrails, CYCLIC_INDI)

            stream = point_prediction.predictionStream(
                TRADE_MODEL_FEATURES, pnt,
                priceIndi, indexIndi, cyclicIndi, patterns,
                priceTrails, indexTrails, cyclicTrails
                )

            category = trade.predict(stream)[0]

            if opts['buy-trail'] and category == 'buy':
                stream = point_prediction.predictionStream(
                    TRAIL_MODEL_FEATURES, pnt,
                    priceIndi, indexIndi, cyclicIndi, patterns,
                    priceTrails, indexTrails, cyclicTrails
                )
                category = trail.predict(stream)[0]

            # debug
            if category == 'trail':
                print('\nwindow: ', win, 'market: ', mkt)

            result = point_analysis.evaluation(opts, category, kl[lInt], pnt)

            if result:
                counter[category][0] += 1
            else:
                counter[category][1] += 1

    summary(counter)

if __name__ == "__main__":
    opts = parseBacktest(sys.argv[1:], basename(__file__))

    main(opts)
