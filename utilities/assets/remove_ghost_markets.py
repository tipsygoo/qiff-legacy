#!/usr/bin/env python3

import sys
from os.path import dirname, realpath
current = dirname(realpath(__file__))
parent = dirname(dirname(current))
sys.path.append(parent)

from filesystem.interface import removeFile

from controllers.sniff_controllers.sniff import sniff_api
from controllers.sniff_controllers.trade import sniffdata_trade_read

from config.strategy.cft.directories import ACTIVE_SNIFF_DIR


def remove():
    """Remove sniffers with trade stage "inspecting" [0]."""

    markets = sniff_api.listActive()

    for market in markets:
        sniffData = sniff_api.load(market)

        if sniffdata_trade_read.stage(sniffData) == 0:
            removeFile(market + '.json', ACTIVE_SNIFF_DIR) and print(f'Ghost market eliminated {market}')

if __name__ == "__main__":

    remove()
