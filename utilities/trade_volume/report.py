#!/usr/bin/env python3

import os, sys
current = os.path.dirname(os.path.realpath(__file__))
parent = os.path.dirname(current)
sys.path.append(os.path.dirname(parent))

from utilities.trade_volume.utils.cmd_options import Report

from utilities.trade_volume.utils.analysis import Analysis
from utilities.trade_volume.utils.summary import GenerateSummary


def printReport(BTC, USD):

  print('Profit: USD {:,.2f}'.format(USD[1] - USD[0]))
  print('\nTotal Volume')
  print('BTC {:,.2f} '.format(BTC[0] + BTC[1]), 'USD {:,.2f}'.format(USD[0] + USD[1]))
  print('\nInvested Volume')
  print('BTC {:,.2f} '.format(BTC[0]), 'USD {:,.2f}'.format(USD[0]))
  print('\nReturned Volume')
  print('BTC {:,.2f} '.format(BTC[1]), 'USD {:,.2f}'.format(USD[1]))


def main(days):

  allFolders = GenerateSummary.listFoldersWithTargetCategory()
  filteredFolders = GenerateSummary.filterByDate(allFolders, days)
  summaryDf = GenerateSummary.generateDf(filteredFolders)

  agg = Analysis.aggregation(summaryDf)
  BTC, USD = Analysis.totals(agg)

  printReport(BTC, USD)


if __name__ == '__main__':

  opts = Report.parseOptions(sys.argv[1:])

  daysToProcess = Report.evaluateOptions(opts)

  main(daysToProcess)
