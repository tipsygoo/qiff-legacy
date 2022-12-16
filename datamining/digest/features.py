#!/usr/bin/env python3

import sys
from os.path import dirname, realpath, basename
current = dirname(realpath(__file__))
parent = dirname(dirname(current))
sys.path.append(parent)

from datetime import datetime as dt

from common.formatting import Text
from filesystem.interface import listDir

from datamining.digest.utils import window, klines, normalize

from datamining.digest.utils.cliopts import parseFeatures

from datamining.digest.utils.fs import tradepointsExist, loadTradepointsData
from datamining.digest.utils.fs import featuresPathVerification, windowFolderVerification

from config.datamining.digest import KLINT_FEATURES, TRADEPOINT_CLASS


def main(opts):
    """
    Iterates over windows and markets, checks if tradepoints files exist
    computes features then dumps dataframes with tradepoints and features to 
    correspoding window/market features folder.

    Parameters
    ----------
        opts (dict): Contains the cmd options set by user to run the script
    """
    start = dt.now()
    windows = window.listAll()
    c = 0

    for win in windows:
        if opts['mkts'] > 0 and opts['mkts'] == c:
            break

        markets = window.markets(win)
        for mkt in markets:
            if opts['mkts'] > 0 and opts['mkts'] == c:
                break

            if windowFolderVerification(win) and tradepointsExist(win, mkt):
                completePath = featuresPathVerification(win, mkt)
                files = listDir(completePath)

                if 'buy' not in files or 'sell' not in files:
                    print('analyzing {} in {}'.format(mkt, win))

                    kl = {}
                    for interval in KLINT_FEATURES:
                        storedKlines = window.listKlines(win, mkt)
                        if 'kl'+interval in storedKlines:
                            kl[interval] = window.loadKlines(win, mkt, interval)

                    tradepoints = {clss:'' for clss in TRADEPOINT_CLASS}
                    for clss in TRADEPOINT_CLASS:
                        tradepoints[clss] = loadTradepointsData(win, mkt, clss)

                    for interval in kl.keys():
                        kl[interval]['Close Time'] = klines.timestampToDatetimeIndex(kl[interval]['Close Time'])

                    lInt = list(kl.keys())[0] ; hInt = list(kl.keys())[1]

                    kl[lInt] = klines.classificationIndicators(kl[lInt])
                    kl[lInt] = klines.classificationPatterns(kl[lInt])
                    kl[hInt]['Close Date'] = kl[hInt]['Close Time'].apply(lambda x: x.date())

                    for clss in TRADEPOINT_CLASS:
                        col = 'in' if clss != 'flat' else 'ptn'

                        if not tradepoints[clss].empty:
                            normValues = normalize.priceIndicators(kl[lInt], kl[hInt], tradepoints[clss][col])
                            normalize.appendPriceIndicators(tradepoints[clss], normValues)

                            normValues = normalize.indexIndicators(kl[lInt], tradepoints[clss][col])
                            normalize.appendIndexIndicators(tradepoints[clss], normValues)

                            normValues = normalize.cyclicIndicators(kl[lInt], tradepoints[clss][col])
                            normalize.appendCyclicIndicators(tradepoints[clss], normValues)

                            normValues = normalize.patterns(kl[lInt], tradepoints[clss][col])
                            normalize.appendPatterns(tradepoints[clss], normValues)

                            normTrails = normalize.trailPrice(kl[lInt], kl[hInt], tradepoints[clss][col])
                            normalize.appendPriceTrails(tradepoints[clss], normTrails)

                            normTrails = normalize.trailIndexIndicators(kl[lInt], tradepoints[clss][col])
                            normalize.appendIndexTrails(tradepoints[clss], normTrails)

                            normTrails = normalize.trailCyclicIndicators(kl[lInt], tradepoints[clss][col])
                            normalize.appendCyclicTrails(tradepoints[clss], normTrails)

                    for clss in TRADEPOINT_CLASS:
                        tradepoints[clss].to_csv(completePath + '/' + clss, index=False)

                    print('...data saved')
                    c+=1

    print(Text.PURPLE + 'Features computed for {} markets'.format(c) + Text.END)
    print(Text.PURPLE + 'Elapsed time: {}sec'.format((dt.now()-start).seconds) + Text.END)

if __name__ == "__main__":
    opts = parseFeatures(sys.argv[1:], basename(__file__))

    main(opts)
