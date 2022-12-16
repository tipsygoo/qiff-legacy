#!/usr/bin/env python3

import sys
from os.path import realpath, dirname
current = dirname(realpath(__file__))
parent = dirname(dirname(dirname(current)))
sys.path.append(parent)

from exchange import exinfo

from controllers.sniff_controllers.sniff import sniff_api
from controllers.sniff_controllers.exchange import sniffdata_exchange_update


def refresh():
    """Manually update market's exchange symbol information and precisions."""
    markets = sniff_api.listActive()

    for market in markets:
        filters = exinfo.marketFilters(market)
        precisions = exinfo.marketPrecision(market)

        sniffData = sniff_api.load(market)
        sniffData = sniffdata_exchange_update.filters(sniffData, filters)
        sniffData = sniffdata_exchange_update.precisions(sniffData, precisions)

        sniff_api.write(market, sniffData)

    print('Exchange information manually updated for active sniffers')

if __name__ == "__main__":

    refresh()
