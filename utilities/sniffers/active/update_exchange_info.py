#!/usr/bin/env python3

import sys
from os.path import realpath, dirname
current = dirname(realpath(__file__))
parent = dirname(dirname(dirname(current)))
sys.path.append(parent)

from exchangeinfo import Exchange

from sniffFunctions import Sniff
from sniffexchangeFunctions import SniffExchangeUpdate


def main():

  exchangeSymbols = Exchange.Symbols()

  markets = Sniff.GetList()

  for market in markets:

    filters = Exchange.MarketFilters(market, exchangeSymbols)

    precisions = Exchange.MarketPrecisions(market, exchangeSymbols)

    sniffData = Sniff.Load(market)

    sniffData = SniffExchangeUpdate.Filters(sniffData, filters)

    sniffData = SniffExchangeUpdate.Precisions(sniffData, precisions)

    Sniff.SaveData(sniffData, market)

  print('Exchange information manually updated for active sniffers')


if __name__ == "__main__":

  main()
