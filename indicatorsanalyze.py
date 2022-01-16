from indicatorsdigest import Digest, MACDData, IndicatorFlag


class Analyze(object):

  def __init__(self):
    pass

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

