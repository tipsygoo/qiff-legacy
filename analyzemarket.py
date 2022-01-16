from helpers import Helper
from unpackfunctions import Unpack

from indicatorsdigest import Digest
from analyze import AnalyzeIndicator

from understandrelationships import Relationship

# from sniffintervalFunctions import SniffIntervalRead


class Price(object):

  def Sentiment(df, relations, ref = [], support = []):

    currentPrice = Digest.LastPrice(df)

    ref =  Helper.RemoveNotDefinedValues(ref)

    support =  Helper.RemoveNotDefinedValues(support)

    refN, refAvg = Unpack.RefTuple(ref)

    highN, highAvg, lowN, lowAvg = Unpack.SupportTuple(support)

    NShip, valShip, HiLoShip = Unpack.Relationship(relations)

    if HiLoShip == 'High>Low':

      if currentPrice < lowAvg < highAvg < refAvg : return ('bear--', 2)

      elif lowAvg < currentPrice < highAvg < refAvg : return ('bear--', 5)

      elif highAvg < currentPrice < refAvg : return ('bear--', 4)

      elif highAvg < refAvg < currentPrice : return ('bear--', 3)

      else : return ('bear--', 1)

    elif HiLoShip == 'High<Low':

      if currentPrice < refAvg < highAvg : return ('bull++', 2)

      elif refAvg < currentPrice < highAvg : return ('bull++', 4)

      elif refAvg < highAvg < currentPrice < lowAvg : return ('bull++', 5)

      elif refAvg < highAvg < lowAvg < currentPrice : return ('bull++', 3)

      else : return ('bull++', 1)

    elif HiLoShip == 'High=Low' or HiLoShip == 'HighOnly':

      if valShip == 'refVal>SupVal':

        if currentPrice < highAvg  < refAvg : return ('bear-', 2)

        elif highAvg < currentPrice < refAvg : return ('bear-', 4)

        elif highAvg < refAvg < currentPrice : return ('bear-', 3)

        else : return ('bear-', 1)

      elif valShip == 'refVal<SupVal':

        if currentPrice < refAvg < highAvg : return ('bull+', 2)

        elif refAvg < currentPrice < highAvg : return ('bull+', 4)

        elif refAvg < highAvg < currentPrice : return ('bull+', 3)

        else : return ('bull+', 1)

      else: return ('valShip', 0)

    else : return ('HiLoShip', 0)


class AnalyzeMarket(object):

  def Sentiment(df, macdDataAll, emaRefResults, emaSupportResults):

    refTuple = Unpack.EMAReferenceResults(emaRefResults) 

    highTuple, lowTuple = Unpack.EMASupportResults(emaSupportResults, True)

    relations = Relationship.Understand([refTuple], [highTuple, lowTuple])

    sentiment = Price.Sentiment(df, relations, [refTuple] , [highTuple, lowTuple])

    return sentiment

  def Data(df, macdDataAll):

    lastRSI = Digest.LastRSI(df)

    rsiFlag, rsiLevel  = AnalyzeIndicator.RSI(df)

    macdData, macdFlagLevel = AnalyzeIndicator.MACD(macdDataAll) 

    macdFlag, macdLevel = Unpack.Tuple(macdFlagLevel)

    cicle = Unpack.MACDData(macdData, opt = 'cicle')

    crossLevel = Unpack.MACDData(macdData, opt = 'crossLevel')

    return cicle, crossLevel, macdFlag, macdLevel, lastRSI, rsiFlag, rsiLevel

