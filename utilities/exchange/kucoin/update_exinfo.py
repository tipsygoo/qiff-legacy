#!/usr/bin/env python3

import sys
from os.path import realpath, dirname
current = dirname(realpath(__file__))
parent = dirname(dirname(dirname(current)))
sys.path.append(parent)

from common.logging import LogAgent
from exchange.kucoin.api.kucoin import KuCoin

from exchange.kucoin import kucoin_symbols_parser
from controllers.exinfo_controllers import exinfo_update


def update():
    """
    Retrieve current exchange symbols' information from API and store binary file on disk.
    """
    message = '<i>Update KuCoin exchange symbols failed</i>'
    status, response = KuCoin.symbols()

    if status == 200:
        parsedSymbolsInfo = kucoin_symbols_parser.symbols(response)
        exinfo_update.kucoinSymbols(parsedSymbolsInfo)

        message = 'Kucoin exchange information retrieved and updated'
        LogAgent.append('EVENT', __file__, 'update', message)

    return message

if __name__ == "__main__":

    update()
