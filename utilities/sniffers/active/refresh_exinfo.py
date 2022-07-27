#!/usr/bin/env python3

import sys
from os.path import realpath, dirname
current = dirname(realpath(__file__))
parent = dirname(dirname(dirname(current)))
sys.path.append(parent)

from exchange.binance import exinfo

from controllers.sniffers.sniff import api_sniff
from controllers.sniffers.sniff_exchange import api_sniff_exchange_update


def refresh():
    """Manually update market's exchange symbol information and precisions."""
    markets = api_sniff.listActive()

    for market in markets:
        filters = exinfo.marketFilters(market)
        precisions = exinfo.marketPrecision(market)

        sniffData = api_sniff.load(market)
        sniffData = api_sniff_exchange_update.filters(sniffData, filters)
        sniffData = api_sniff_exchange_update.precision(sniffData, precisions)

        api_sniff.write(market, sniffData)

    print('Exchange information manually updated for active sniffers')

if __name__ == "__main__":

    refresh()
