from unpackfunctions import Unpack


class SniffIntervalUpdate(object):

  def MaxMin(sniffData, interval, MaxMin):
  
    Max, Min = Unpack.MaxMin(MaxMin) 

    sniffData['intervals'][interval]['max'] = Max
    sniffData['intervals'][interval]['min'] = Min
    
    return sniffData

  def EMAReference(sniffData, interval, emaRefResults):
    
    emaRefN, emaRefVal = Unpack.EMAReferenceResults(emaRefResults)
    
    sniffData['intervals'][interval]['indicators']['ema_ref']['n'] = emaRefN
    sniffData['intervals'][interval]['indicators']['ema_ref']['value'] = float(f'{emaRefVal:.8f}')
    
    return sniffData

  def EMASupport(sniffData, interval, emaSupportResults):
    
    emaSupHighN, emaSupHighAvg, emaSupLowN, emaSupLowAvg = Unpack.EMASupportResults(emaSupportResults)
    
    sniffData['intervals'][interval]['indicators']['ema_support']['high']['n'] = emaSupHighN
    sniffData['intervals'][interval]['indicators']['ema_support']['high']['value'] = float(f'{emaSupHighAvg:.8f}')

    sniffData['intervals'][interval]['indicators']['ema_support']['low']['n'] = emaSupLowN
    sniffData['intervals'][interval]['indicators']['ema_support']['low']['value'] = float(f'{emaSupLowAvg:.8f}')

    return sniffData

  def RSI(sniffData, interval, rsiResults, rsiNormData):
    
    lastRSI, rsiFlagLevel = Unpack.Tuple(rsiResults)
    
    sniffData['intervals'][interval]['indicators']['rsi']['last_value'] = lastRSI
    sniffData['intervals'][interval]['indicators']['rsi']['direction'] = rsiFlagLevel

    normRSI, normRsiFlagLevel = Unpack.Tuple(rsiNormData)

    sniffData['intervals'][interval]['normalization']['indicators']['rsi']['last_value'] = normRSI
    sniffData['intervals'][interval]['normalization']['indicators']['rsi']['direction'] = normRsiFlagLevel
    
    return sniffData

  def MACD(sniffData, interval, macdData, normMacdData):
    
    cicle, crossLevel, macdLevel = Unpack.Triplet(macdData)

    sniffData['intervals'][interval]['indicators']['macd']['cicle'] = cicle
    sniffData['intervals'][interval]['indicators']['macd']['cross_level'] = crossLevel
    sniffData['intervals'][interval]['indicators']['macd']['direction'] = macdLevel

    normCicle, normCrossLevel, normMacdLevel = Unpack.Triplet(normMacdData)

    sniffData['intervals'][interval]['normalization']['indicators']['macd']['cicle'] = normCicle
    sniffData['intervals'][interval]['normalization']['indicators']['macd']['cross_level'] = normCrossLevel
    sniffData['intervals'][interval]['normalization']['indicators']['macd']['direction'] = normMacdLevel
    
    return sniffData

  def Sentiment(sniffData, interval, marketSentiment, normSentiment):

    movement, level = Unpack.Tuple(marketSentiment)

    sniffData['intervals'][interval]['sentiment']['movement'] = movement
    sniffData['intervals'][interval]['sentiment']['level'] = level

    normMovement, normLevel = Unpack.Tuple(normSentiment)

    sniffData['intervals'][interval]['normalization']['sentiment']['movement'] = normMovement
    sniffData['intervals'][interval]['normalization']['sentiment']['level'] = normLevel

    return sniffData

  def NormalizedPrice(sniffData, interval, normPrice):

    sniffData['intervals'][interval]['normalization']['price'] = normPrice

    return sniffData

class SniffIntervalRead(object):

  def EMAReference(sniffData, interval):
    
    n = sniffData['intervals'][interval]['indicators']['ema_ref']['n']
    avgValue = sniffData['intervals'][interval]['indicators']['ema_ref']['value']
    
    return (n, avgValue)

  def EMASupport(sniffData, interval):
    
    nHigh = sniffData['intervals'][interval]['indicators']['ema_support']['high']['n']
    avgHigh = sniffData['intervals'][interval]['indicators']['ema_support']['high']['value']

    nLow = sniffData['intervals'][interval]['indicators']['ema_support']['low']['n']
    avgLow = sniffData['intervals'][interval]['indicators']['ema_support']['low']['value']

    return (nHigh, avgHigh), (nLow, avgLow)

  def RSI(sniffData, interval):

    lastRSI = sniffData['intervals'][interval]['indicators']['rsi']['last_value']
    rsiFlag = sniffData['intervals'][interval]['indicators']['rsi']['direction_flag']['flag']
    rsiLevel = sniffData['intervals'][interval]['indicators']['rsi']['direction_flag']['level']
    
    return lastRSI, rsiFlag, rsiLevel

  def MACD(sniffData, interval):
    
    cicle = sniffData['intervals'][interval]['indicators']['macd']['cicle']
    crossLevel = sniffData['intervals'][interval]['indicators']['macd']['cross_level']
    flag = sniffData['intervals'][interval]['indicators']['macd']['direction_flag']['flag']
    flagLevel = sniffData['intervals'][interval]['indicators']['macd']['direction_flag']['level']
    
    return cicle, crossLevel, flag, flagLevel

  def MaxMin(sniffData, interval):
    
    maxValue = sniffData['intervals'][interval]['max']

    minValue = sniffData['intervals'][interval]['min']
    
    return maxValue, minValue

