import time

from random import randint

from formatting import Text

from datetime import timedelta
from datetime import datetime as dt

from config import trailStopMargin
from config import quoteAssets, tradeInterval, allIntervals


class Stamp(object):

  def Create(): 

    return int(time.time() * 1000)

  def ToISO(timeStamp = False, current = True):

    stamp = int(time.time()) if current else timeStamp/1000
      
    return dt.fromtimestamp(stamp).strftime('%Y%m%d %H%M%S')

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


class Time(object):

  def CountDown(timeStamp, sec):

    startTime = dt.fromtimestamp(timeStamp/1000)

    endTime = startTime + timedelta(seconds=sec)

    # delta = endTime - dt.now()

    if dt.now() > endTime:

      return True
    
    return False


class DateTime():

  def DeltaDaysFromNowISO(date):

    days = (dt.strptime(date, '%Y%m%d') - dt.now()).days

    return days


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
      
      number = number + str(randint(1, 99))

    return number

  def ListOfRandomNumbers(size, a, b):

    random = []

    for n in range(size):

      number = randint(a, b)

      if number not in random:

        random.append(number)

      else: 

          n-=1

    return random

  def GetUsefulIntervals(getAll = False):

    if not getAll:

      usefulIntervals = []

      for interval in allIntervals:

        if interval != tradeInterval:

          usefulIntervals.append(interval)

      return usefulIntervals

    return allIntervals

  def GetAboveIntervals():
    
    allIntervals = Helper.GetUsefulIntervals(True)
    
    if tradeInterval in allIntervals:
    
      tradingIntervalIndex = allIntervals.index(tradeInterval)

      if tradingIntervalIndex < len(allIntervals) - 1:

        aboveIntervals = []

        for i in range(tradingIntervalIndex + 1 , len(allIntervals)):

          aboveIntervals.append(allIntervals[i])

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

  def GetQuoteAsset(market):
    
    for quoteAsset in quoteAssets :
        
      idx = len(quoteAsset)

      if market[-idx:] == quoteAsset: 
        
        return quoteAsset
    
    return False

  def GetBaseAsset(market):

    for quoteAsset in quoteAssets:
      
      idx = len(quoteAsset)

      if market[-idx:] == quoteAsset:
        
        return market[:-idx]
    
    return False

  def GetBaseMarkets():

    # baseMarkets = []

    # for asset in quoteAssets:

    #   if asset != 'USDT':

    #     baseMarkets.append(asset + 'USDT')

    baseMarkets = ['BTCUSDT']

    return baseMarkets

  def ReSizeSellRegistries(registries):

    if registries >= len(trailStopMargin) - 1:

      registries = len(trailStopMargin) - 1

    return registries

  def ParseLastOrderError(errorsString):

    if errorsString:

      return errorsString.split(', ')[-1]

    return ''


class FormatString():

  def DeltaPercent(deltaPercent):

    color = Text.GREEN if deltaPercent > 0 else Text.RED

    formatedString = color + '{:.2f}%'.format(deltaPercent) + Text.END

    return formatedString

