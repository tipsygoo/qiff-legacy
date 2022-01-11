import math
import random

from topassets import Tops

from sniffFunctions import Sniff

from config import simultaneousSniffers

from formatting import Text


class Swiping(object):

  def AssignSwipingPositions(markets, nsMain):

    totalMarkets = len(markets) ; random.shuffle(markets)

    nsMain.swipingPositions = math.ceil(totalMarkets / simultaneousSniffers)

    for position in range(nsMain.swipingPositions):

      init = position * simultaneousSniffers

      endIndex = init + simultaneousSniffers

      end = endIndex if endIndex < totalMarkets else totalMarkets

      for index in range(init, end):

        sniffData = Sniff.Load(markets[index])

        sniffData = Sniff.SetSwipingPosition(sniffData, position)

        Sniff.SaveData(sniffData, markets[index])

  def Position(topsTimeStamp, swipingPositions):

    elapsedSeconds = Tops.ElapsedSecondsFromTimeStamp(topsTimeStamp)

    factorizedSeconds = math.floor(elapsedSeconds / 10)

    return factorizedSeconds % swipingPositions

