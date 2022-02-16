import os
import json

import pandas as pd

from utilities.helpers import Helper, Stamp

from utilities.formatting import Text

from exchangeinfo import Exchange
from unpackfunctions import Unpack
from normalization import Normalize
from ktheaders import klinesCustomHeaders
from basemarketindicators import MarketIndicators

from config.directories.cft import BASE_INDICATORS_FOLDER
from config.indicators.cft import MACD_FLAG_LEVELS, RSI_FLAG_LEVELS, BASE_INTERVALS


class BaseIndicator(object):

  def __init__():
    pass

  def Construct(baseMarket, interval):

    indi_dict = {}
    norm_dict = {}

    indicatorsDict = {
                      'ema_ref' : { 'n' : -1, 'value' : -1 },
                      'ema_support' : {
                                        'high' : { 'n' : -1, 'value' : -1 }, 
                                        'low' : { 'n' : -1, 'value' : -1 } 
                                      },
                      'rsi' : {
                                'last_value' : -1,
                                'direction_flag' : { 'level' : -1, 'flag' : 0 }
                              },
                      'macd' : {
                                'cicle' : -1,
                                'cross_level' : -1,
                                'direction_flag' : { 'level' : -1, 'flag' : 0 }
                               }
                      }

    sentiment = { 'movement' : 'NaN', 'level' : -1 }

    normSentiment = { 'movement' : 'NaN', 'level' : -1 }

    normIndicators = {
                      'rsi' : {
                                'last_value' : -1 ,
                                'direction_flag' : { 'level': -1, 'flag': -1 }
                              },
                      'macd' : {
                                'cicle' : -1,
                                'cross_level' : -1,
                                'direction_flag' : { 'level': -1, 'flag': -1 }
                                }
                      }

    normDict = { 'price' : -1, 'indicators' : normIndicators, 'sentiment' : normSentiment }

    intervalDict = { baseMarket : {
                                    'updated_on' : Stamp.Create(),
                                    'price' : -1,
                                    'intervals' : {
                                                    interval : {
                                                                  'max' : -1, 
                                                                  'min' : -1,
                                                                  'indicators' : indicatorsDict,
                                                                  'sentiment' : sentiment,
                                                                  'normalization' : normDict
                                                                }
                                                    }
                                  }
                   }

    return intervalDict

  def Save(market, data):

    path = os.getcwd() + '/' + BASE_INDICATORS_FOLDER + '/'

    filename = market + '.json'

    try:

      dump = json.dumps(data)

      with open(path + filename, 'w') as f:

        f.write(dump)

        return True

    except Exception as e:

      print("log: Couldn't save sniff, " + market + ", please check")
      print(Text.RED + 'error: ' + Text.BOLD + str(e) + Text.END)

      return False

  def Update(market, baseIndicator, results = []):

    for result in results:

      interval, payload = Unpack.Tuple(result)

      lastPrice, emaRefResults, emaSupportResults, rsiResults, macdResults, marketSentiment, MaxMin = Unpack.Results(payload)

      baseIndicator = IndicatorUpdate.Price(market, interval, baseIndicator, lastPrice, MaxMin)

      baseIndicator = IndicatorUpdate.EMAReference(market, interval, baseIndicator, emaRefResults)

      baseIndicator = IndicatorUpdate.EMASupport(market, interval, baseIndicator, emaSupportResults)

      baseIndicator = IndicatorUpdate.RSI(market, interval, baseIndicator, rsiResults)

      baseIndicator = IndicatorUpdate.MACD(market, interval, baseIndicator, macdResults)

      baseIndicator = IndicatorUpdate.Sentiment(market, interval, baseIndicator, marketSentiment)

    return baseIndicator

  def Read(baseMarket):
    
    fileName = baseMarket + '.json'  
              
    path = os.getcwd() + '/' + BASE_INDICATORS_FOLDER + '/' + fileName

    try: 
    
      with open(path) as f: 
  
        data = json.load(f)

        return data

    except Exception as e: 
      
      print(e)

      return False

class IndicatorUpdate(object):

  def __init__():
    pass

  def Price(market, interval, baseIndicator, price, MaxMin):

    Max, Min = Unpack.MaxMin(MaxMin)

    baseIndicator[market]['price'] = price

    baseIndicator[market]['intervals'][interval]['max'] = Max

    baseIndicator[market]['intervals'][interval]['min'] = Min

    baseIndicator[market]['intervals'][interval]['normalization']['price'] = Normalize.FeatureScaling(price, Min, Max)

    return baseIndicator

  def EMAReference(market, interval, baseIndicator, emaRefResults):

    emaRefN, emaRefVal = Unpack.EMAReferenceResults(emaRefResults)

    baseIndicator[market]['intervals'][interval]['indicators']['ema_ref']['n'] = emaRefN
    baseIndicator[market]['intervals'][interval]['indicators']['ema_ref']['value'] = emaRefVal

    return baseIndicator

  def EMASupport(market, interval, baseIndicator, emaSupportResults):

    emaSupHighN, emaSupHighAvg, emaSupLowN, emaSupLowAvg = Unpack.EMASupportResults(emaSupportResults)

    baseIndicator[market]['intervals'][interval]['indicators']['ema_support']['high']['n'] = emaSupHighN
    baseIndicator[market]['intervals'][interval]['indicators']['ema_support']['high']['value'] = emaSupHighAvg
    baseIndicator[market]['intervals'][interval]['indicators']['ema_support']['low']['n'] = emaSupLowN
    baseIndicator[market]['intervals'][interval]['indicators']['ema_support']['low']['value'] = emaSupLowAvg

    return baseIndicator

  def RSI(market, interval, baseIndicator, rsiResults):

    lastRSI, rsiDirectionFlag, rsiFlagLevel = Unpack.RSIResults(rsiResults)

    baseIndicator[market]['intervals'][interval]['indicators']['rsi']['last_value'] = lastRSI
    baseIndicator[market]['intervals'][interval]['indicators']['rsi']['direction_flag']['flag'] = rsiDirectionFlag
    baseIndicator[market]['intervals'][interval]['indicators']['rsi']['direction_flag']['level'] = rsiFlagLevel

    baseIndicator[market]['intervals'][interval]['normalization']['indicators']['rsi']['last_value'] = lastRSI/100
    baseIndicator[market]['intervals'][interval]['normalization']['indicators']['rsi']['direction_flag']['flag'] = int(rsiDirectionFlag)
    baseIndicator[market]['intervals'][interval]['normalization']['indicators']['rsi']['direction_flag']['level'] = Normalize.FeatureScaling(rsiFlagLevel, 0, len(RSI_FLAG_LEVELS))

    return baseIndicator

  def MACD(market, interval, baseIndicator, macdResults):

    macdData, flagLevel = Unpack.MACDResults(macdResults)
    flag, level = Unpack.Tuple(flagLevel)

    macdCicle = Unpack.MACDData(macdData, opt = 'cicle')
    macdCrossLevel = Unpack.MACDData(macdData, opt = 'crossLevel')

    baseIndicator[market]['intervals'][interval]['indicators']['macd']['cicle'] = macdCicle
    baseIndicator[market]['intervals'][interval]['indicators']['macd']['cross_level'] = macdCrossLevel
    baseIndicator[market]['intervals'][interval]['indicators']['macd']['direction_flag']['flag'] = flag
    baseIndicator[market]['intervals'][interval]['indicators']['macd']['direction_flag']['level'] = level

    baseIndicator[market]['intervals'][interval]['normalization']['indicators']['macd']['cicle'] = Normalize.Cicle(macdCicle)
    baseIndicator[market]['intervals'][interval]['normalization']['indicators']['macd']['cross_level'] = macdCrossLevel
    baseIndicator[market]['intervals'][interval]['normalization']['indicators']['macd']['direction_flag']['flag'] = int(flag)
    baseIndicator[market]['intervals'][interval]['normalization']['indicators']['macd']['direction_flag']['level'] = Normalize.FeatureScaling(level, 0, len(MACD_FLAG_LEVELS))

    return baseIndicator

  def Sentiment(market, interval, baseIndicator, marketSentiment):

    movement, level = Unpack.Tuple(marketSentiment)

    baseIndicator[market]['intervals'][interval]['sentiment']['movement'] = movement
    baseIndicator[market]['intervals'][interval]['sentiment']['level'] = level

    baseIndicator[market]['intervals'][interval]['normalization']['sentiment']['movement'] = Normalize.Sentiment(movement)
    baseIndicator[market]['intervals'][interval]['normalization']['sentiment']['level'] = Normalize.FeatureScaling(level, 0, 5)

    return baseIndicator

class SubProcess(object):

  def __init__(self):
    pass

  def InitInstances(marketsDict, markets):

    instances = []

    for market in markets:

      for interval in BASE_INTERVALS:
      
        instances.append(marketsDict[market].intervalDict[interval]['initialize_P'])

    return instances

  def GetIndicatorsFromQ(marketsDict, market):

    results = []

    while not marketsDict[market].q.empty():

      results.append(marketsDict[market].q.get())

    return results

def createMarketsDictionary(markets):

  marketsDict = dict((market, 'NaN') for market in markets)

  for market in markets:

    marketsDict[market] = MarketIndicators(
                                            market,
                                            pd.DataFrame(columns = klinesCustomHeaders),
                                            BASE_INTERVALS
                                          ) 

  return marketsDict

def constructAndSave(marketObject, markets):

  saveCnt = 0

  for market in markets: 

    for interval in BASE_INTERVALS:

      baseIndicator = BaseIndicator.Construct(market, interval)

      results = SubProcess.GetIndicatorsFromQ(marketObject, market)

      baseIndicator = BaseIndicator.Update(market, baseIndicator, results)

    if BaseIndicator.Save(market, baseIndicator):

      saveCnt += 1

  return saveCnt

def init():

  # exInfo = Exchange.ReadInfo()

  baseMarkets = Helper.GetBaseMarkets()

  marketsDict = createMarketsDictionary(baseMarkets)

  init_P = SubProcess.InitInstances(marketsDict, baseMarkets)

  for process in init_P: 

    process.start()

  for process in init_P:

    process.join()

  saveCnt = constructAndSave(marketsDict, baseMarkets)

  return '{} base indicator(s) saved'.format(saveCnt)

def main():

  notification = init()

  print(notification)

if __name__ == "__main__":

  main()

