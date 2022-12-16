#!/usr/bin/env python3

import sys
from os.path import dirname, realpath
current = dirname(realpath(__file__))
parent = dirname(dirname(current))
sys.path.append(parent)

from common.logging import LogAgent
from filesystem.interface import listDir, removeFolderRecursively

from config.strategy.cft.directories import MARKET_TEMPDATA_DIR


def cleanup():
    """Remove all temporary market data from disk."""

    for market in listDir(MARKET_TEMPDATA_DIR):
        if removeFolderRecursively(market, MARKET_TEMPDATA_DIR):
            LogAgent.append('INFO', __file__, 'cleanup', f'Temporary data eliminated {market}', verbose=True)

if __name__ == "__main__":

    cleanup()
