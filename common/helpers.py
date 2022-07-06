import time

import random

# from datetime import timedelta
from datetime import datetime as dt

from config.cft.assets import QUOTE_ASSETS
from config.cft.trade import DYNAMIC_TRAIL_STOP_MARGIN
from config.cft.indicators import TRADE_INTERVAL, ALL_INTERVALS


class Stamp(object):

  def Create(): 

    return int(time.time() * 1000)

  def ToParse():

    return dt.fromtimestamp(int(time.time())).strftime('%Y-%m-%d')

  def CurrentISO():

    return dt.fromtimestamp(int(time.time())).strftime('%Y%m%d %H%M%S')

  def ISO(timeStamp):

    return dt.fromtimestamp(timeStamp/1000).strftime('%Y%m%d %H%M%S')

  def ToNotify():

    return dt.fromtimestamp(int(time.time())).strftime('%d%m%Y %H:%M:%S')

  def ToDateTime(timeStamp):

    return dt.fromtimestamp(timeStamp/1000)

  def ToDateTimeIndex(timeStamp):

    return dt.fromtimestamp(timeStamp/1000).strftime('%Y-%m-%d %H:%M:%S')


# class Time(object):

#   def CountDown(timeStamp, sec):

#     startTime = dt.fromtimestamp(timeStamp/1000)

#     endTime = startTime + timedelta(seconds=sec)

#     return True if dt.now() > endTime else False


# class DateTime():

#   def DeltaDaysFromNowISO(date):

#     days = (dt.strptime(date, '%Y%m%d') - dt.now()).days

#     return days


class Helper(object):

  def SafeDivision(x, y):

    return x/y if y else 0

  def Truncate(n , decimals = 0):

    multiplier = 10 ** decimals

    number = int(n * multiplier) / multiplier

    return number if decimals > 0 else int(number)

  def RandomNumber():

    number = ''

    for x in range(0, 4):

      number = number + str(random.randint(1, 99))

    return number

  # def ListOfRandomNumbers(a, b, size):

  #   return random.sample(range(a,b), size)

  #   random = []

  #   for n in range(size):

  #     number = randint(a, b)

  #     if number not in random:

  #       random.append(number)

  #     else: 

  #         n-=1

  #   return random

  def GetUsefulIntervals(getAll = False):

    if not getAll:

      usefulIntervals = []

      for interval in ALL_INTERVALS:

        if interval != TRADE_INTERVAL:

          usefulIntervals.append(interval)

      return usefulIntervals

    return ALL_INTERVALS

  def GetAboveIntervals():

    ALL_INTERVALS = Helper.GetUsefulIntervals(True)

    if TRADE_INTERVAL in ALL_INTERVALS:

      tradingIntervalIndex = ALL_INTERVALS.index(TRADE_INTERVAL)

      if tradingIntervalIndex < len(ALL_INTERVALS) - 1:

        aboveIntervals = []

        for i in range(tradingIntervalIndex + 1 , len(ALL_INTERVALS)):

          aboveIntervals.append(ALL_INTERVALS[i])

        return aboveIntervals

    return list()

  def RemoveNotDefinedValues(params = []):

    if params:

      filteredParams = []

      for para in params:

        if para[1] != -1:

          filteredParams.append(para)

      return filteredParams

    return params

  def GetQuoteAsset(market, quoteAssets = QUOTE_ASSETS):

    for quoteAsset in quoteAssets:

      idx = len(quoteAsset)

      if market[-idx:] == quoteAsset: 

        return quoteAsset

    return False

  def GetBaseAsset(market, quoteAssets = QUOTE_ASSETS):

    for quoteAsset in quoteAssets:

      idx = len(quoteAsset)

      if market[-idx:] == quoteAsset:

        return market[:-idx]

    return False

  def GetBaseMarkets():

    # baseMarkets = []

    # for asset in QUOTE_ASSETS:

    #   if asset != 'USDT':

    #     baseMarkets.append(asset + 'USDT')

    baseMarkets = ['BTCUSDT']

    return baseMarkets

  def TransformRegistryForDynamicTrailIdx(registries):

    if registries >= len(DYNAMIC_TRAIL_STOP_MARGIN) - 1:

      registries = len(DYNAMIC_TRAIL_STOP_MARGIN) - 1

    return registries

  def ParseLastOrderError(errorsString):

    if errorsString:

      return errorsString.split(', ')[-1]

    return ''

  def IsTradable(market, exInfo):

    try:

      return True if exInfo[market]['status'] == 'TRADING' else False

    except:

      return False

  def RemoveJsonExtension(filesList):

    newList = []

    for file in filesList:

      newList.append(''.join(list(file)[:-5]))

    return newList

  def isLaveragedToken(market):
    """
    Retuns True if market contains the strings 'UPUSDT' or 'DOWNUSDT'

    Args:
      market (str): name of the market

    Returns:
      bool
    """
    return  market.find('UPUSDT') != -1 or market.find('DOWNUSDT') != -1
