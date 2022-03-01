from time import sleep

from binance import Binance
from dataframes import DataFrame

from ktheaders import klinesOriginalHeaders

from config.datamining.collect import COLLECT_INTERVALS
from config.datamining.directories import MINING_DATA_PATH, KLINES_FOLDER


def dumpKlines(markets, category, windowDir):

  for i, market in enumerate(markets):

    not i and i % 5 == 0 and sleep(25)

    print('...', category, market, COLLECT_INTERVALS)

    for interval, limit in COLLECT_INTERVALS:

      response, submit = Binance.GetKlines(market, interval, limit)

      if submit:

        df = DataFrame.Construct(response, klinesOriginalHeaders)

        klinesPath = MINING_DATA_PATH + '/' + KLINES_FOLDER
        path = klinesPath + '/' + windowDir + '/' + category + '/' + market
        fileName =  'kl' + interval 

        df.to_csv(path + '/' + fileName)
