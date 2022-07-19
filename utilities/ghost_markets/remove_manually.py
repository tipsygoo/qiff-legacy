#!/usr/bin/env python3

import sys
from os.path import dirname, realpath
current = dirname(realpath(__file__))
parent = dirname(dirname(current))
sys.path.append(parent)

from filesystem.interface import removeFile

from sniffFunctions import Sniff
from snifftradeFunctions import SniffTradeRead

from config.cft.directories import ACTIVE_SNIFF_PATH


def main():

  markets = Sniff.GetList()

  for market in markets:

    sniffData = Sniff.Load(market)

    if SniffTradeRead.Status(sniffData) == 0:

      removeFile(market + '.json', ACTIVE_SNIFF_PATH) and print('Ghost market eliminated ' + market)

if __name__ == "__main__":

  main()
