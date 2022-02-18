#!/usr/bin/env python3

import os, sys
current = os.path.dirname(os.path.realpath(__file__))
parent = os.path.dirname(current)
sys.path.append(os.path.dirname(parent))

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
