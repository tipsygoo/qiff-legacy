import numpy as np

from exchangeinfo import Exchange
from dataframes import CreateDataFrame

from pretreat.dataframes import processTickers24h

from config.datamining.assets import QUOTE_ASSETS
from config.datamining.directories import MINING_DATA_PATH, TICKERS_FOLDER

from config.datamining.collect import MARKET_MOVES
from config.datamining.collect import BUY_MOVE_TH, SELL_MOVE_TH, FLAT_MOVE_TH


def dumpTickers24h(dumpTime):

  df, submit = CreateDataFrame.Tickers24()

  if submit:

    completePath = MINING_DATA_PATH + '/' + TICKERS_FOLDER
    fileName = dumpTime.strftime('%Y%m%d %H%M%S')

    df.to_csv(completePath + '/' + fileName)
    return True

  return False

def initializeTickers24h(ticker):

  for key in ticker.keys():

    ticker[key] = processTickers24h(ticker[key], Exchange.Symbols(), QUOTE_ASSETS)

  return ticker

def analyzeTickers24hWithCategories(ticker):

  idxs = dict((move, {}) for move in MARKET_MOVES)
  markets = dict((move, []) for move in MARKET_MOVES)

  for key in range(1, len(ticker.keys())):

    delta = ticker[key]['Last Price'] / ticker[0]['Last Price'] - 1

    idxs['buy'][key] = np.where(delta >= BUY_MOVE_TH)[0]
    idxs['sell'][key] = np.where(delta <= SELL_MOVE_TH)[0]
    idxs['flat'][key] = np.where((delta >= FLAT_MOVE_TH[0]) & (delta <= FLAT_MOVE_TH[1]))[0]

  buyIdxs = np.unique(np.concatenate(list(idxs['buy'].values()))).tolist()
  sellIdxs = np.unique(np.concatenate(list(idxs['sell'].values()))).tolist()
  flatIdxs = np.unique(np.concatenate(list(idxs['flat'].values()))).tolist()

  markets['buy'] = ticker[0].iloc[buyIdxs]['Symbol'].values
  markets['sell'] = ticker[0].iloc[sellIdxs]['Symbol'].values
  markets['flat'] = ticker[0].iloc[flatIdxs]['Symbol'].values

  return markets

def analyzeTickers24h(ticker):

  idxs = {move:{} for move in MARKET_MOVES}

  for key in range(1, len(ticker.keys())):

    delta = ticker[key]['Last Price'] / ticker[0]['Last Price'] - 1

    idxs['buy'][key] = np.where(delta >= BUY_MOVE_TH)[0]
    idxs['sell'][key] = np.where(delta <= SELL_MOVE_TH)[0]

  buyIdxs = np.unique(np.concatenate(list(idxs['buy'].values())))
  sellIdxs = np.unique(np.concatenate(list(idxs['sell'].values())))

  mktsIdxs = np.unique(np.concatenate([buyIdxs.tolist(), sellIdxs.tolist()])).tolist()
  markets = ticker[0].iloc[mktsIdxs]['Symbol'].values

  return markets
