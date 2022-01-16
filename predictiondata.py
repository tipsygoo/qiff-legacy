from unpackfunctions import Unpack
from normalization import NormalizeIndicator

from indicatorsdigest import Digest

from market import AnalyzeMarket
from indicatorsanalyze import AnalyzeIndicator

from sniffintervalFunctions import SniffIntervalUpdate

#from config import baseInterval
from config import tradeInterval, upperInterval 


class Append(object):

  def PriceData(market, sniffData, df, interval, predictionData):

    price = Digest.LastPrice(df)
    MaxMin = Digest.MaxMin(df)

    ## Max Min
    sniffData = SniffIntervalUpdate.MaxMin(sniffData, interval, MaxMin)

    ## Price
    Max, Min = Unpack.Tuple(MaxMin)
    normPrice = NormalizeIndicator.Price(price, Max, Min)
    sniffData = SniffIntervalUpdate.NormalizedPrice(sniffData, interval, normPrice)

    predictionData += [normPrice]

    return sniffData, predictionData

  def EMAsAndSentimentData(market, sniffData, df, interval, predictionData, macdDataAll):

    emaRefResults = AnalyzeIndicator.EMAReference(df)
    emaSupportResults = AnalyzeIndicator.EMASupport(df, emaRefResults[0], macdDataAll)

    marketSentiment = AnalyzeMarket.Sentiment(df, emaRefResults, emaSupportResults)

    ## EMAs
    sniffData = SniffIntervalUpdate.EMAReference(sniffData, interval, emaRefResults)
    sniffData = SniffIntervalUpdate.EMASupport(sniffData, interval, emaSupportResults)

    ## Market Sentiment
    movement, level = Unpack.Tuple(marketSentiment)
    normMovement, normLevel = NormalizeIndicator.TradeSentiment(movement, level)
    sniffData = SniffIntervalUpdate.Sentiment(sniffData, interval, marketSentiment, [normMovement, normLevel])

    predictionData += [normMovement, normLevel]

    return sniffData, predictionData

  def RSIData(market, sniffData, df, interval, predictionData):

    rsi = Digest.LastRSI(df)
    rsiFlag, rsiLevel  = AnalyzeIndicator.RSI(df)

    normRSI, normRSILevel = NormalizeIndicator.RSI(rsi, rsiLevel)
    sniffData = SniffIntervalUpdate.RSI(sniffData, interval, [rsi, rsiLevel], [normRSI, normRSILevel])

    predictionData += [normRSI, normRSILevel]

    return sniffData, predictionData

  def MACDData(market, sniffData, interval, predictionData, macdDataAll):

    macdData, macdFlagLevel = AnalyzeIndicator.MACD(macdDataAll) 

    macdFlag, macdLevel = Unpack.Tuple(macdFlagLevel)
    cicle = Unpack.MACDData(macdData, opt = 'cicle')
    crossLevel = Unpack.MACDData(macdData, opt = 'crossLevel')

    normCicle, normCrossLevel, normMacdLevel = NormalizeIndicator.MACD(cicle, crossLevel, macdLevel)
    sniffData = SniffIntervalUpdate.MACD(sniffData, interval, [cicle, crossLevel, macdLevel], [normCicle, normCrossLevel, normMacdLevel])

    predictionData += [normCicle, normCrossLevel, normMacdLevel]

    return sniffData, predictionData

  # def IntervalIndicators(market, sniffData, df, interval):

  #   price = Digest.LastPrice(df)
  #   MaxMin = Digest.MaxMin(df)
  #   macdDataAll = Digest.MACD(df)

  #   emaRefResults = AnalyzeIndicator.EMAReference(df)
  #   emaSupportResults = AnalyzeIndicator.EMASupport(df, emaRefResults[0], macdDataAll)

  #   marketSentiment = AnalyzeMarket.Sentiment(df, emaRefResults, emaSupportResults)

  #   predictionData = []

  #   ## Max Min
  #   sniffData = SniffIntervalUpdate.MaxMin(sniffData, interval, MaxMin)

  #   ## Price
  #   Max, Min = Unpack.Tuple(MaxMin)
  #   normPrice = NormalizeIndicator.Price(price, Max, Min)
  #   sniffData = SniffIntervalUpdate.NormalizedPrice(sniffData, interval, normPrice)
  #   predictionData.append(normPrice)

  #   ## EMAs
  #   sniffData = SniffIntervalUpdate.EMAReference(sniffData, interval, emaRefResults)
  #   sniffData = SniffIntervalUpdate.EMASupport(sniffData, interval, emaSupportResults)

  #   ## Market Sentiment
  #   movement, level = Unpack.Tuple(marketSentiment)
  #   normMovement, normLevel = NormalizeIndicator.TradeSentiment(movement, level)
  #   sniffData = SniffIntervalUpdate.Sentiment(sniffData, interval, marketSentiment, [normMovement, normLevel])
  #   predictionData.append(normMovement)
  #   predictionData.append(normLevel)


  #   ## INDICATORS
  #   rsi = Digest.LastRSI(df)
  #   rsiFlag, rsiLevel  = AnalyzeIndicator.RSI(df)
  #   macdData, macdFlagLevel = AnalyzeIndicator.MACD(macdDataAll) 
  #   macdFlag, macdLevel = Unpack.Tuple(macdFlagLevel)
  #   cicle = Unpack.MACDData(macdData, opt = 'cicle')
  #   crossLevel = Unpack.MACDData(macdData, opt = 'crossLevel')

  #   ## RSI
  #   normRSI, normRSILevel = NormalizeIndicator.RSI(rsi, rsiLevel)
  #   sniffData = SniffIntervalUpdate.RSI(sniffData, interval, [rsi, rsiLevel], [normRSI, normRSILevel])
  #   predictionData.append(normRSI)
  #   predictionData.append(normRSILevel)

  #   ## MACD
  #   normCicle, normCrossLevel, normMacdLevel = NormalizeIndicator.MACD(cicle, crossLevel, macdLevel)
  #   sniffData = SniffIntervalUpdate.MACD(sniffData, interval, [cicle, crossLevel, macdLevel], [normCicle, normCrossLevel, normMacdLevel])
  #   predictionData.append(normCicle)
  #   predictionData.append(normCrossLevel)
  #   predictionData.append(normMacdLevel)

  #   return sniffData, predictionData

  # def BaseIndicators(market, sniffData, interval):

  #   predictionData = []

  #   normalizedBaseData = sniffData['intervals'][interval]['normalization']

  #   predictionData.append(normalizedBaseData['price'])

  #   predictionData.append(normalizedBaseData['sentiment']['movement'])
  #   predictionData.append(normalizedBaseData['sentiment']['level'])

  #   predictionData.append(normalizedBaseData['indicators']['rsi']['last_value'])
  #   predictionData.append(normalizedBaseData['indicators']['rsi']['direction'])

  #   predictionData.append(normalizedBaseData['indicators']['macd']['cicle'])
  #   predictionData.append(normalizedBaseData['indicators']['macd']['cross_level'])
  #   predictionData.append(normalizedBaseData['indicators']['macd']['direction'])

  #   return predictionData

  def Sequence(market, sniffData, df, interval, predictionData):

    macdDataAll = Digest.MACD(df)

    sniffData, predictionData = Append.PriceData(market, sniffData, df, interval, predictionData)
    sniffData, predictionData = Append.EMAsAndSentimentData(market, sniffData, df, interval, predictionData, macdDataAll)
    sniffData, predictionData = Append.RSIData(market, sniffData, df, interval, predictionData)
    sniffData, predictionData = Append.MACDData(market, sniffData, interval, predictionData, macdDataAll)

    return sniffData, predictionData

class PredictionData(object):

  def CreateDataList(sniff, df, u_df):

    predictionData = []

    sniff.data, predictionData = Append.Sequence(sniff.market, sniff.data, df, tradeInterval, predictionData)

    sniff.data, predictionData = Append.Sequence(sniff.market, sniff.data, u_df, upperInterval, predictionData)

    # sniff.data, pdata = Append.IntervalIndicators(sniff.market, sniff.data, df, tradeInterval)

    # predictionData += pdata

    # sniff.data, pdata = Append.IntervalIndicators(sniff.market, sniff.data, u_df, upperInterval)

    # predictionData += pdata

    # predictionData += Append.BaseIndicators(sniff.market, sniff.data, baseInterval)

    predictionData += [sniff.data['change']]

    return sniff.data, predictionData

# [0.04, 0.11, 0.4, 0.4, 0.29, 0, 0, 0.0, 0.49, 0.66, 0.8, 0.39, 0.43, 1, 0.3, 0.0, 0.304]

