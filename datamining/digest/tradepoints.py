#!/usr/bin/env python3

import sys
from os.path import dirname, realpath, basename
current = dirname(realpath(__file__))
parent = dirname(dirname(current))
sys.path.append(parent)

from datetime import datetime as dt

from common.formatting import Text

from common.helper import lvgt

from filesystem.interface import listDir

from datamining.digest.utils import window, klines
from datamining.digest.utils import buy_points, sell_points, loss_points
from datamining.digest.utils import buy_locations, sell_locations, flat_locations

from datamining.digest.utils.fs import dataPathVerification
from datamining.digest.utils.tradepoints import tradePoints, onlySellPoints

from datamining.digest.utils.cliopts import parseTradepoints

from config.datamining.digest import BUY_MAX_WAIT
from config.datamining.digest import TRADEPOINT_KLINT
from config.datamining.digest import FILTER_BUYINS_HIGHAMP, FILTER_BUYINS_ABOVE
from config.datamining.digest import FILTER_SELLINS_HIGHAMP, FILTER_SELLINS_BELOW


def settingsConfirmation(opts):
    """
    Ask user to confirm execution of the script

    Parameters
    ----------
        opts (dict): Script's options variables
    """
    if opts['lvgt']:
        userInput = input(f'Analyzing Laverage Tokens, BUY_MAX_WAIT={BUY_MAX_WAIT}. Continue? yes/no \n')

        if userInput != 'yes':
            sys.exit(2)

def missingFilesReport(info):
    """
    Print information about files not found during execution

    Parameters
    ----------
        info (dict): The data of missing files
    """
    if info['markets']:
        print('Missing Files: \n')
        for i, mkt in enumerate(info['markets']):
            print('{} not found in {}'.format(mkt, info['windows'][i]))
        print('-' * 20, '\n')

def getTradePoints(kl):
    """
    Load klines, find tradepoints and apply filters to extract locations

    Parameters
    ----------
        kl (pandas DataFrame): Dataset with market's klines

    Returns
    ----------
        (pandas Dataframe, pandas Dataframe, pandas Dataframe, pandas Dataframe, pandas Dataframe)
    """
    kl = klines.tradepointsIndicators(kl)

    buyPoints, sellPoints, buyLossPoints, sellLossPoints, flatSegments = tradePoints(kl)

    buyPoints = buy_points.removeTrailPointByLoss(buyPoints, buyLossPoints)
    if FILTER_BUYINS_HIGHAMP:
        buyPoints = buy_points.highAmplitudeFilter(kl, buyPoints)
    if FILTER_BUYINS_ABOVE:
        buyPoints = buy_points.aboveIndicatorFilter(kl, buyPoints)

    buyLocs  = buy_locations.processBuyLocations(kl, buyPoints)

    if buyLocs.empty:
        sellPoints = onlySellPoints(kl)
    if FILTER_SELLINS_HIGHAMP:
        sellPoints = sell_points.highAmplitudeFilter(kl, sellPoints)
    if FILTER_SELLINS_BELOW:
        sellPoints = sell_points.belowIndicatorFilter(kl, sellPoints)

    buyLossPoints = loss_points.removeLossUnderIdx(buyLossPoints)
    buyLossPoints= loss_points.filterLossBelowIndicator(kl, buyLossPoints)
    sellLossPoints = loss_points.removeLossUnderIdx(sellLossPoints)
    sellLossPoints= loss_points.filterSellLossAboveIndicator(kl, sellLossPoints)

    sellLocs = sell_locations.processSellLocations(kl, sellPoints)
    buyLossLocs = buy_locations.processBuyLossLocations(kl, buyLossPoints)

    sellLossLocs = sell_locations.processSellLossLocations(kl, sellLossPoints)
    sellLossLocs = sell_locations.removeSellLossCloseToSellLocs(sellLocs, sellLossLocs)

    flatLocs = flat_locations.processFlatLocations(kl, buyLocs, sellLocs, flatSegments)

    return (buyLocs, sellLocs, buyLossLocs, sellLossLocs, flatLocs)

def main(opts):
    """
    Iterates over windows and markets and extract tradepoints klines

    Parameters
    ----------
        opts (dict): Contains the cmd options set by user to run the script
    """
    start = dt.now()
    windows = window.listAll()

    c = 0
    missing = {'markets':[], 'windows':[]}

    for win in windows:
        if opts['mkts'] > 0 and opts['mkts'] == c:
            break

        markets = window.markets(win)
        for mkt in markets:
            if opts['mkts'] > 0 and opts['mkts'] == c:
                break

            if opts['all'] or (opts['lvgt'] and lvgt(mkt)) or (not opts['lvgt'] and not lvgt(mkt)):
                completePath = dataPathVerification(win, mkt)
                files = listDir(completePath)

                if 'buy' not in files or 'sell' not in files:
                    kl = window.loadKlines(win, mkt, TRADEPOINT_KLINT)

                    if not kl.empty:
                        print('analyzing {} in {}'.format(mkt, win))
                        buys, sells, bloss, sloss, flats = getTradePoints(kl)

                        buys['class'] = 'buy'
                        sells['class'] = 'sell'
                        bloss['class'] = 'buy-loss'
                        sloss['class'] = 'sell-loss'
                        flats['class'] = 'flat'

                        buys.to_csv(completePath + '/' + 'buy', index=False)
                        sells.to_csv(completePath + '/' + 'sell', index=False)
                        bloss.to_csv(completePath + '/' + 'buy-loss', index=False)
                        sloss.to_csv(completePath + '/' + 'sell-loss', index=False)
                        flats.to_csv(completePath + '/' + 'flat', index=False)

                        print('...data saved')
                        c+=1
                    else:
                        missing['markets'].append(mkt) ; missing['windows'].append(win)

    missingFilesReport(missing)

    print(Text.PURPLE + 'Trade point extraction completed for {} markets'.format(c) + Text.END)
    print(Text.PURPLE + 'Elapsed time: {}sec'.format((dt.now()-start).seconds) + Text.END)

if __name__ == "__main__":
    opts = parseTradepoints(sys.argv[1:], basename(__file__))
    settingsConfirmation(opts)

    main(opts)
