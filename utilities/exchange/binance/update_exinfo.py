#!/usr/bin/env python3

import sys
from os.path import realpath, dirname
current = dirname(realpath(__file__))
parent = dirname(dirname(dirname(current)))
sys.path.append(parent)

from common.logging import LogAgent
from exchange.binance.api.binance import Binance

from exchange.binance import binance_info_parser
from controllers.exinfo_controllers import exinfo_update


def update():
    """
    Retrieve current exchange information from API and store binary files on disk.
    """
    message = '<i>Update Binance exchange information failed</i>'
    status, response = Binance.exchange()

    if status == 200:
        parsedSymbolsInfo = binance_info_parser.symbols(response)
        parsedExchangeInfo = binance_info_parser.exchange(response)
        exinfo_update.binanceSymbols(parsedSymbolsInfo)
        exinfo_update.binanceExchangeData(parsedExchangeInfo)

        message = 'Binance exchange information retrieved and updated'
        LogAgent.append('EVENT', __file__, 'update', message)

    return message

if __name__ == "__main__":

    update()
