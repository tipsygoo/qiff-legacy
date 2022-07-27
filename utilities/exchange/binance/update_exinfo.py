#!/usr/bin/env python3

import sys
from os.path import realpath, dirname
current = dirname(realpath(__file__))
parent = dirname(dirname(dirname(current)))
sys.path.append(parent)

from filesystem.io import writePickle

from binance import Binance
from exchange.binance import parser

from common.logging import LogAgent

from config.exchange.binance import BINANCE_INFO_DIR


def update():
    """Retrieve current exchange information from API and store binary files on disk."""
    exchange, submit = Binance.ExchangeInfo()

    message = '<i>Update exchange information failed</i>'

    if submit:
        writePickle(BINANCE_INFO_DIR, 'symbols', parser.symbols(exchange))
        writePickle(BINANCE_INFO_DIR, 'exchange', parser.exchange(exchange))

        message = 'Exchange information retrieved and updated'
        LogAgent.append('EVENT', __file__, 'update', message)

    return message

if __name__ == "__main__":

    update()
