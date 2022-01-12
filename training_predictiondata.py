import pandas as pd

# from fileexplorer import Load
from filemanagement import JsonFile

from unpackfunctions import Unpack
from normalization import Normalize
from ktheaders import klinesCustomHeaders

from training_marketindicators import MarketIndicators

from config import macdFlagLevels, rsiFlagLevels


class Retrieve(object):

  def MacdIndicator(indicators):
      
    cicle = Unpack.IntervalData(indicators, 'cicle')
    crossLevel = Unpack.IntervalData(indicators, 'crossLevel')
    macdFlag = Unpack.IntervalData(indicators, 'macdFlag')
    macdLevel = Unpack.IntervalData(indicators, 'macdLevel')

    return cicle, crossLevel, macdFlag, macdLevel

  def RSIIndicator(indicators):
      
    lastRSI = Unpack.IntervalData(indicators, 'lastRSI')
    rsiFlag = Unpack.IntervalData(indicators, 'rsiFlag')
    rsiLevel = Unpack.IntervalData(indicators, 'rsiLevel')
    
    return lastRSI, rsiFlag, rsiLevel

  def TradeInfo(sentiment):
      
    movement, level = Unpack.Tuple(sentiment)
    
    return movement, level

  def MaxMin(MaxMin):
      
    Max, Min = Unpack.Tuple(MaxMin)
    
    return Max, Min

class Normalization(object):

  def Trade(movement, level):
      
    movement = Normalize.Sentiment(movement)
    level = Normalize.FeatureScaling(level, 0, 5)
    
    return movement, level

  def RSI(rsi, rsiFlag, rsiLevel):
      
    rsi = rsi/100
    rsiFlag = int(rsiFlag)
    rsiLevel = Normalize.FeatureScaling(rsiLevel, 0, len(rsiFlagLevels))

    return rsi, rsiFlag, rsiLevel

  def MACD(cicle, crossLevel, macdFlag, macdLevel):
      
    cicle = Normalize.Cicle(cicle)
    crossLevel = crossLevel
    macdFlag = int(macdFlag)
    macdLevel = Normalize.FeatureScaling(macdLevel, 0, len(macdFlagLevels))

    return cicle, crossLevel, macdFlag, macdLevel

  def Price(price, Max, Min):
      
    price = Normalize.FeatureScaling(price, Min, Max)
    
    return price

class Indicator(object):

  def Macd(indicators):
      
    cicle, crossLevel, macdFlag, macdLevel = Retrieve.MacdIndicator(indicators)

    cicle, crossLevel, macdFlag, macdLevel = Normalization.MACD(cicle, crossLevel, macdFlag, macdLevel)
    
    return cicle, crossLevel, macdFlag, macdLevel

  def Rsi(indicators):

    rsi, rsiFlag, rsiLevel = Retrieve.RSIIndicator(indicators)

    rsi, rsiFlag, rsiLevel = Normalization.RSI(rsi, rsiFlag, rsiLevel)
    
    return rsi, rsiFlag, rsiLevel

  def TradeSentiment(sentiment):
      
    movement, level = Retrieve.TradeInfo(sentiment)

    movement, level = Normalization.Trade(movement, level)
    
    return movement, level

  def TradePrice(price, MaxMin):
      
    Max, Min = Retrieve.MaxMin(MaxMin)

    price = Normalization.Price(price, Max, Min)
    
    return price

class Append(object):

  def IntervalIndicators(market, df, interval):
      
    predictionData = []
    
    mktIndi = MarketIndicators(market, pd.DataFrame(columns = klinesCustomHeaders))
    
    price, indicators, marketSentiment, MaxMin = mktIndi.Initialize(interval, df)
    
    price = Indicator.TradePrice(price, MaxMin)
    predictionData.append(price)
    
    movement, level = Indicator.TradeSentiment(marketSentiment)
    predictionData.append(movement)
    predictionData.append(level)
    
    rsi, rsiFlag, rsiLevel = Indicator.Rsi(indicators)
    predictionData.append(rsi)
    predictionData.append(rsiLevel)
    
    cicle, crossLevel, macdFlag, macdLevel = Indicator.Macd(indicators)
    predictionData.append(cicle)
    predictionData.append(crossLevel)
    predictionData.append(macdLevel)
    
    return predictionData

  def BaseIndicators(directory, market, baseMarket):
      
    predictionData = []
    fileName = market + '.json'

    jsonData = JsonFile.Load(fileName, directory)

    baseData = jsonData['base_data'][baseMarket]

    normalizedBaseData = baseData['intervals']['1w']['normalization']

    predictionData.append(normalizedBaseData['price'])

    predictionData.append(normalizedBaseData['sentiment']['movement'])
    predictionData.append(normalizedBaseData['sentiment']['level'])
    
    predictionData.append(normalizedBaseData['indicators']['rsi']['last_value'])
    predictionData.append(normalizedBaseData['indicators']['rsi']['direction_flag']['level'])
    
    predictionData.append(normalizedBaseData['indicators']['macd']['cicle'])
    predictionData.append(normalizedBaseData['indicators']['macd']['cross_level'])
    predictionData.append(normalizedBaseData['indicators']['macd']['direction_flag']['level'])
    
    predictionData.append(jsonData['market_change'])
    
    return predictionData

