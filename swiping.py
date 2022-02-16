import math

from topassets import Tops

from sniffFunctions import Sniff
from snifftradeFunctions import SniffTradeRead

from config.strategy.cft import SIMULTANEOUS_SNIFFERS


def marketsToSwept(markets):

  sweepMarkets = []

  for market in markets:

    sniffData = Sniff.Load(market)

    if SniffTradeRead.Status(sniffData) == 0:

      sweepMarkets += [market]

  return sweepMarkets


class Swiping(object):

  def AssignPositions(markets, nsMain):

    sweepMarkets = marketsToSwept(markets)

    totalMarkets = len(sweepMarkets)

    nsMain.swipingPositions = math.ceil(totalMarkets / SIMULTANEOUS_SNIFFERS)

    for position in range(nsMain.swipingPositions):

      start = position * SIMULTANEOUS_SNIFFERS

      endIdx = start + SIMULTANEOUS_SNIFFERS

      end = endIdx if endIdx < totalMarkets else totalMarkets

      for idx in range(start, end):

        sniffData = Sniff.Load(sweepMarkets[idx])

        sniffData = Sniff.SetSwipingPosition(sniffData, position)

        Sniff.SaveData(sniffData, sweepMarkets[idx])

  def Position(topsTimeStamp, swipingPositions):

    elapsedSeconds = Tops.ElapsedSecondsFromTimeStamp(topsTimeStamp)

    factorizedSeconds = math.floor(elapsedSeconds / 10)

    return factorizedSeconds % swipingPositions

