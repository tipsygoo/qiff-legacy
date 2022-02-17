from unpackfunctions import Unpack
from normalization import NormalizeIndicator

from indicatorsdigest import Digest

from analyze import AnalyzeMarket, AnalyzeIndicator

from sniffintervalFunctions import SniffIntervalUpdate

from config.cft.indicators import TRADE_INTERVAL, UPPER_INTERVAL 


class Append(object):

  def PriceData(df, predictionData, sniffData=False, interval=False):

    price = Digest.LastPrice(df)
    MaxMin = Digest.MaxMin(df)

    Max, Min = Unpack.Tuple(MaxMin)
    normPrice = NormalizeIndicator.Price(price, Max, Min)

    predictionData += [normPrice]

    if sniffData:

      sniffData = SniffIntervalUpdate.MaxMin(sniffData, interval, MaxMin)
      sniffData = SniffIntervalUpdate.NormalizedPrice(sniffData, interval, normPrice)

      return sniffData, predictionData

    return predictionData

  def EMAsAndSentimentData(df, predictionData, macdDataAll, sniffData=False, interval=False):

    emaRefResults = AnalyzeIndicator.EMAReference(df)
    emaSupportResults = AnalyzeIndicator.EMASupport(df, emaRefResults[0], macdDataAll)

    marketSentiment = AnalyzeMarket.Sentiment(df, emaRefResults, emaSupportResults)

    movement, level = Unpack.Tuple(marketSentiment)
    normMovement, normLevel = NormalizeIndicator.TradeSentiment(movement, level)

    predictionData += [normMovement, normLevel]

    if sniffData:

      sniffData = SniffIntervalUpdate.EMAReference(sniffData, interval, emaRefResults)
      sniffData = SniffIntervalUpdate.EMASupport(sniffData, interval, emaSupportResults)
      sniffData = SniffIntervalUpdate.Sentiment(sniffData, interval, marketSentiment, [normMovement, normLevel])

      return sniffData, predictionData

    return predictionData

  def RSIData(df, predictionData, sniffData=False, interval=False):

    rsi = Digest.LastRSI(df)
    rsiFlag, rsiLevel  = AnalyzeIndicator.RSI(df)

    normRSI, normRSILevel = NormalizeIndicator.RSI(rsi, rsiLevel)

    predictionData += [normRSI, normRSILevel]

    if sniffData:

      sniffData = SniffIntervalUpdate.RSI(sniffData, interval, [rsi, rsiLevel], [normRSI, normRSILevel])

      return sniffData, predictionData

    return predictionData

  def MACDData(predictionData, macdDataAll, sniffData = False, interval=False):

    macdData, macdFlagLevel = AnalyzeIndicator.MACD(macdDataAll) 

    macdFlag, macdLevel = Unpack.Tuple(macdFlagLevel)
    cicle = Unpack.MACDData(macdData, opt = 'cicle')
    crossLevel = Unpack.MACDData(macdData, opt = 'crossLevel')

    normCicle, normCrossLevel, normMacdLevel = NormalizeIndicator.MACD(cicle, crossLevel, macdLevel)

    predictionData += [normCicle, normCrossLevel, normMacdLevel]

    if sniffData:

      sniffData = SniffIntervalUpdate.MACD(sniffData, interval, [cicle, crossLevel, macdLevel], [normCicle, normCrossLevel, normMacdLevel])

      return sniffData, predictionData

    return predictionData

  def Sequence(df, predictionData, sniffData = False, interval=False):

    macdDataAll = Digest.MACD(df)

    if sniffData:

      sniffData, predictionData = Append.PriceData(df, predictionData, sniffData, interval)
      sniffData, predictionData = Append.EMAsAndSentimentData(df, predictionData, macdDataAll, sniffData, interval)
      sniffData, predictionData = Append.RSIData(df, predictionData, sniffData, interval)
      sniffData, predictionData = Append.MACDData(predictionData, macdDataAll, sniffData, interval)

      return sniffData, predictionData

    else:

      predictionData = Append.PriceData(df, predictionData)
      predictionData = Append.EMAsAndSentimentData(df, predictionData, macdDataAll)
      predictionData = Append.RSIData(df, predictionData)
      predictionData = Append.MACDData(predictionData, macdDataAll)

      return predictionData


class PredictionData(object):

  def CreateDataList(sniff, df, u_df):

    predictionData = []

    sniff.data, predictionData = Append.Sequence(df, predictionData, sniff.data, TRADE_INTERVAL)

    sniff.data, predictionData = Append.Sequence(u_df, predictionData, sniff.data, UPPER_INTERVAL)

    predictionData += [sniff.data['change']]

    return sniff.data, predictionData

