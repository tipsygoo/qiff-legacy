from utilities.helpers import Helper
from unpackfunctions import Unpack
from indicatorsdigest import Digest, MACDData, IndicatorFlag

from understandrelationships import Relationship


def computeSentiment(df, relations, ref = [], support = []):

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


class AnalyzeMarket():

  def Sentiment(df, emaRefResults, emaSupportResults):

    refTuple = Unpack.EMAReferenceResults(emaRefResults) 

    highTuple, lowTuple = Unpack.EMASupportResults(emaSupportResults, True)

    relations = Relationship.Understand([refTuple], [highTuple, lowTuple])

    sentiment = computeSentiment(df, relations, [refTuple] , [highTuple, lowTuple])

    return sentiment


class AnalyzeIndicator():

  def EMAReference(df):

    emaRefN, emaVal = Digest.EMARef(df, n = 300)

    return emaRefN, emaVal

  def EMASupport(df, emaRefN, macdDataAll):

    macdDataPartial = MACDData.GetPartialData(macdDataAll, cicles = 2)

    emaSupportResults = Digest.EMASupport(df, emaRefN, macdDataPartial)

    return emaSupportResults

  def RSI(df):

    rsiDeltas = Digest.RSIDeltas(df)

    rsiFlag, level = IndicatorFlag.RSI(rsiDeltas)

    return  rsiFlag, level 

  def MACD(macdDataAll):

    macdLastData = MACDData.GetLastData(macdDataAll, opt = 'all')

    macdFlagLevel = Digest.MACDFlag(macdDataAll)    

    return macdLastData, macdFlagLevel

