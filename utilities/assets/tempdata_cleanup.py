#!/usr/bin/env python3

import sys
from os.path import dirname, realpath
current = dirname(realpath(__file__))
parent = dirname(dirname(current))
sys.path.append(parent)

from common.formatting import Text
from common.logging import LogAgent
from filesystem.interface import listDir, removeFolderRecursively

from config.cft.directories import MARKET_TEMPDATA_DIR


def cleanup():
    """Remove all temporary market data from disk"""
    for market in listDir(MARKET_TEMPDATA_DIR):
        if removeFolderRecursively(market, MARKET_TEMPDATA_DIR):
            message = f'Temporary data eliminated {market}'
            stdout = Text.CYAN + message + Text.END
            LogAgent.append('INFO', __file__, 'cleanup', message)
            print(stdout)

if __name__ == "__main__":

    cleanup()
