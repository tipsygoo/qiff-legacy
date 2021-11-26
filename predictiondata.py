from unpackfunctions import Unpack
from normalization import Normalize

from marketindicators import MarketIndicators

from sniffintervalFunctions import SniffIntervalUpdate

from config import macdFlagLevels, rsiFlagLevels
from config import tradeInterval, upperInterval, baseInterval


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

  def TradeInfo(marketSentiment):

    movement, level = Unpack.Tuple(marketSentiment)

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

    normCicle, normCrossLevel, normMacdFlag, normMacdLevel = Normalization.MACD(cicle, crossLevel, macdFlag, macdLevel)

    return cicle, crossLevel, macdFlag, macdLevel, normCicle, normCrossLevel, normMacdFlag, normMacdLevel

  def Rsi(indicators):

    rsi, rsiFlag, rsiLevel = Retrieve.RSIIndicator(indicators)

    normRSI, normRSIFlag, normRSILevel = Normalization.RSI(rsi, rsiFlag, rsiLevel)

    return rsi, rsiFlag, rsiLevel, normRSI, normRSIFlag, normRSILevel

  def TradeSentiment(sentiment):

    movement, level = Retrieve.TradeInfo(sentiment)

    normMovement, normLevel = Normalization.Trade(movement, level)

    return movement, level, normMovement, normLevel

  def TradePrice(price, MaxMin):

    Max, Min = Retrieve.MaxMin(MaxMin)

    price = Normalization.Price(price, Max, Min)

    return price


class Append(object):

  def IntervalIndicators(market, sniffData, df, interval):

    predictionData = []

    price, MaxMin, indicators, marketSentiment, emaRefResults, emaSupportResults = MarketIndicators.Results(df)

    ## Max Min
    sniffData = SniffIntervalUpdate.MaxMin(sniffData, interval, MaxMin)

    ## Price
    normPrice = Indicator.TradePrice(price, MaxMin)
    sniffData = SniffIntervalUpdate.NormalizedPrice(sniffData, interval, normPrice)
    predictionData.append(normPrice)

    ## EMAs
    sniffData = SniffIntervalUpdate.EMAReference(sniffData, interval, emaRefResults)
    sniffData = SniffIntervalUpdate.EMASupport(sniffData, interval, emaSupportResults)

    ## Market Sentiment
    movement, level, normMovement, normLevel = Indicator.TradeSentiment(marketSentiment)
    sniffData = SniffIntervalUpdate.Sentiment(sniffData, interval, marketSentiment, [normMovement, normLevel])
    predictionData.append(normMovement)
    predictionData.append(normLevel)

    ## RSI
    rsi, rsiFlag, rsiLevel, normRSI, normRSIFlag, normRSILevel = Indicator.Rsi(indicators)
    sniffData = SniffIntervalUpdate.RSI(sniffData, interval, [rsi, rsiLevel], [normRSI, normRSILevel])
    predictionData.append(normRSI)
    predictionData.append(normRSILevel)

    ## MACD
    cicle, crossLevel, macdFlag, macdLevel, normCicle, normCrossLevel, normMacdFlag, normMacdLevel = Indicator.Macd(indicators)
    sniffData = SniffIntervalUpdate.MACD(sniffData, interval, [cicle, crossLevel, macdLevel], [normCicle, normCrossLevel, normMacdLevel])
    predictionData.append(normCicle)
    predictionData.append(normCrossLevel)
    predictionData.append(normMacdLevel)

    return sniffData, predictionData

  def BaseIndicators(market, sniffData, interval):

    predictionData = []

    normalizedBaseData = sniffData['intervals'][interval]['normalization']

    predictionData.append(normalizedBaseData['price'])

    predictionData.append(normalizedBaseData['sentiment']['movement'])
    predictionData.append(normalizedBaseData['sentiment']['level'])

    predictionData.append(normalizedBaseData['indicators']['rsi']['last_value'])
    predictionData.append(normalizedBaseData['indicators']['rsi']['direction'])

    predictionData.append(normalizedBaseData['indicators']['macd']['cicle'])
    predictionData.append(normalizedBaseData['indicators']['macd']['cross_level'])
    predictionData.append(normalizedBaseData['indicators']['macd']['direction'])

    return predictionData


class PredictionData(object):

  def Process(sniff, df, u_df):

    predictionData = []

    sniff.data, pdata = Append.IntervalIndicators(sniff.market, sniff.data, df, tradeInterval)

    predictionData += pdata

    sniff.data, pdata = Append.IntervalIndicators(sniff.market, sniff.data, u_df, upperInterval)

    predictionData += pdata

    # predictionData += Append.BaseIndicators(sniff.market, sniff.data, baseInterval)

    predictionData.append(sniff.data['change'])

    return sniff.data, predictionData

