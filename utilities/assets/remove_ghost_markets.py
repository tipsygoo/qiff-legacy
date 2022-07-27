#!/usr/bin/env python3

import sys
from os.path import dirname, realpath
current = dirname(realpath(__file__))
parent = dirname(dirname(current))
sys.path.append(parent)

from filesystem.interface import removeFile

from controllers.sniffers.sniff import api_sniff
from controllers.sniffers.sniff_trade import api_sniff_trade_read

from config.cft.directories import ACTIVE_SNIFF_PATH


def remove():
    """
    Remove sniffers with trade stage "inspecting" [0]
    """
    markets = api_sniff.listActive()

    for market in markets:
        sniffData = api_sniff.load(market)

        if api_sniff_trade_read.stage(sniffData) == 0:
            removeFile(market + '.json', ACTIVE_SNIFF_PATH) and print(f'Ghost market eliminated {market}')

if __name__ == "__main__":

    remove()
