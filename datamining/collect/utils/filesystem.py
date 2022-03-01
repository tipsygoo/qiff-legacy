from filemanager import SystemCommand

from config.datamining.collect import KLINES_CAT
from config.datamining.directories import MINING_DATA_PATH, KLINES_FOLDER


def createWindowDirStructure(markets, fistFrame, lastFrame):

  window = fistFrame + '-' + lastFrame
  path = MINING_DATA_PATH + '/' + KLINES_FOLDER

  if SystemCommand.MakeDirectory(window, path):

    flags = []

    for category in KLINES_CAT:

      if SystemCommand.MakeDirectory(category, path + '/' + window):

        for market in markets[category]:

          flags.append(SystemCommand.MakeDirectory(market, path + '/' + window + '/' + category) )

    return window if all(flags) else False

  return False
