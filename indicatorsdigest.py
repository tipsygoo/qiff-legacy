import numpy as np

from unpackfunctions import Unpack
from labels import Indi, LBL, nToLabel

from config.cft.indicators import MACD_FLAG_LEVELS, RSI_FLAG_LEVELS


class MACDData(object):

  def GetLastData(macdData, opt = 'all'):

    if macdData:

      if opt == 'section' : return macdData[-1:][0][0]

      elif opt == 'picVal' : return macdData[-1:][0][1]

      elif opt == 'cicle' : return macdData[-1:][0][2]

      elif opt == 'crossLevel' : return macdData[-1:][0][3]

      elif opt == 'directions' : return macdData[-1:][0][4]

      else : return macdData[-1:][0]

    return list()

  def GetPartialData(macdData, cicles = 1):

    if macdData and len(macdData) >= cicles:

      return macdData[-cicles:]

    return macdData


class MACDHelper(object):

  def DefineSections(df, points, m, length):

    secStart = points[m][1]

    if m == length - 1:

      secEnd = df.shape[0] - 1

      size = df.shape[0] - secStart  

    else:

      secEnd = points[m + 1][0]

      size = secEnd - secStart + 1

    startVal = df.iloc[secStart][LBL.hist]

    endVal = df.iloc[secEnd][LBL.hist] 

    start = (startVal, secStart)

    end = (endVal, secEnd)

    return start, end, size

  def DefineDirections(df, cicle, start, size):

    directions = [] 

    secStart = start[1]

    for i in range(1, size):

      valueAhead = df.iloc[secStart + i][LBL.hist]

      valueBehind = df.iloc[secStart + i - 1][LBL.hist]

      delta = valueAhead - valueBehind                  

      if cicle == 'negative' : delta *= -1

      if delta > 0:

        directions.append('up')

      elif delta < 0:

        directions.append('down')

      else:

        directions.append('flat')

    return directions

  def CicleCrossingIndicator(refVal, picVal, cicle):

    if cicle == 'positive':

      if 0 < refVal <=  picVal * 0.05 : return 0.95                        
      elif picVal * 0.05 < refVal <= picVal * 0.10 : return 0.90
      elif picVal * 0.10 < refVal <= picVal * 0.15 : return 0.85   
      elif picVal * 0.15 < refVal <= picVal * 0.20 : return 0.80
      elif picVal * 0.20 < refVal <= picVal * 0.25 : return 0.75
      elif picVal * 0.25 < refVal <= picVal * 0.30 : return 0.70   
      elif picVal * 0.30 < refVal <= picVal * 0.35 : return 0.65
      elif picVal * 0.35 < refVal <= picVal * 0.40 : return 0.60     
      elif picVal * 0.40 < refVal <= picVal * 0.45 : return 0.55
      elif picVal * 0.45 < refVal <= picVal * 0.50 : return 0.50     
      elif picVal * 0.50 < refVal <= picVal * 0.55 : return 0.45
      elif picVal * 0.55 < refVal <= picVal * 0.60 : return 0.40
      elif picVal * 0.60 < refVal <= picVal * 0.65 : return 0.35
      elif picVal * 0.65 < refVal <= picVal * 0.70 : return 0.30
      elif picVal * 0.70 < refVal <= picVal * 0.75 : return 0.25
      elif picVal * 0.75 < refVal <= picVal * 0.80 : return 0.20
      elif picVal * 0.80 < refVal <= picVal * 0.85 : return 0.15
      elif picVal * 0.85 < refVal <= picVal * 0.90 : return 0.10
      elif picVal * 0.90 < refVal <= picVal * 0.95 : return 0.05
      else : return 0

    elif cicle == 'negative':

      if 0 > refVal >=  picVal * 0.05 : return 0.95                        
      elif picVal * 0.05 > refVal >= picVal * 0.10 : return 0.90
      elif picVal * 0.10 > refVal >= picVal * 0.15 : return 0.85   
      elif picVal * 0.15 > refVal >= picVal * 0.20 : return 0.80
      elif picVal * 0.20 > refVal >= picVal * 0.25 : return 0.75
      elif picVal * 0.25 > refVal >= picVal * 0.30 : return 0.70  
      elif picVal * 0.30 > refVal >= picVal * 0.35 : return 0.65
      elif picVal * 0.35 > refVal >= picVal * 0.40 : return 0.60 
      elif picVal * 0.40 > refVal >= picVal * 0.45 : return 0.55 
      elif picVal * 0.45 > refVal >= picVal * 0.50 : return 0.50
      elif picVal * 0.50 > refVal >= picVal * 0.55 : return 0.45 
      elif picVal * 0.55 > refVal >= picVal * 0.60 : return 0.40
      elif picVal * 0.60 > refVal >= picVal * 0.65 : return 0.35
      elif picVal * 0.65 > refVal >= picVal * 0.70 : return 0.30
      elif picVal * 0.70 > refVal >= picVal * 0.75 : return 0.25
      elif picVal * 0.75 > refVal >= picVal * 0.80 : return 0.20
      elif picVal * 0.80 > refVal >= picVal * 0.85 : return 0.15
      elif picVal * 0.85 > refVal >= picVal * 0.90 : return 0.10
      elif picVal * 0.90 > refVal >= picVal * 0.95 : return 0.05
      else : return 0

  def CicleIndi(df, cicle, section):

    start, end = Unpack.Tuple(section)

    startVal, startIdx = Unpack.Tuple(start)

    endVal, endIdx = Unpack.Tuple(end)

    # sectIdxTuple = (startIdx, endIdx)

    if cicle == 'positive':

      picVal = df[startIdx:endIdx][LBL.hist].max()               ## If trend is going "UP", get max value 

      crossLevel = MACDHelper.CicleCrossingIndicator(endVal, picVal, cicle)

      return picVal, crossLevel

    elif cicle == 'negative':

      picVal = df[startIdx:endIdx][LBL.hist].min()              ## If trend is going "DOWN", get min value

      crossLevel = MACDHelper.CicleCrossingIndicator(endVal, picVal, cicle)

      return picVal, crossLevel


class EMAHelper(object):

  def AssignNValue(df, nIdx):

    emaNlist = EMAHelper.nList(reverse = True)

    n = emaNlist[nIdx]

    lastIdx = df.shape[0] - 1

    value = df.iloc[lastIdx][nToLabel[n]]

    return value

  def MergeSections(sectionsList):

    totalSections = len(sectionsList)

    startIdx = 0 ; endIdx = 0

    for i in range(0 , totalSections):

      startVal, startSecIdx, endVal, endSecIdx = Unpack.MACDSection(sectionsList[i], bySection = False)

      if i == 0:

        startIdx = startSecIdx

      if i == totalSections - 1:

        endIdx = endSecIdx   

    return startIdx, endIdx

  def GetBandFactor(df, sectionsList):

    startIdx, endIdx = EMAHelper.MergeSections(sectionsList)

    if startIdx:

      if startIdx != endIdx: 

        bandFactor = df[startIdx : endIdx][Indi.price].std()

        return bandFactor

    return 0

  def nList(reverse = False):

    nList = list(nToLabel.keys())

    if reverse:

      nList.reverse()

    return nList


class IndicatorHelper(object):

  def FindEMAInBand(df, refN, sectionsList):

    pointsInsideBand = []

    nlist = EMAHelper.nList(reverse = True)

    for ema in nlist:

      pointsInsideBand.append(0)

    idxAboveRef = nlist.index(refN) + 1

    if idxAboveRef < len(nlist):

      bandFactor = EMAHelper.GetBandFactor(df, sectionsList)

      startIdx, endIdx = EMAHelper.MergeSections(sectionsList)

      for i in range(idxAboveRef, len(nlist)):

        n = nlist[i]

        for idx in range(startIdx, endIdx):

          currentEMAVal = df.iloc[idx][nToLabel[n]]

          closePrice = df.iloc[idx][LBL.clP]

          openPrice = df.iloc[idx][LBL.opP]

          midPrice = (closePrice + openPrice) / 2

          if bandFactor > 0:

            bottonBorder =  midPrice - bandFactor

            topBorder = midPrice + bandFactor

          else:

            if closePrice > openPrice:

              bottonBorder = openPrice

              topBorder = closePrice

            else:

              bottonBorder = closePrice

              topBorder = openPrice

          if bottonBorder < currentEMAVal < topBorder:

            pointsInsideBand[i] += 1

    return pointsInsideBand

  def GetSupportEMAs(df, pointsInBand):

    counter = 0 ; highN = -1 ; lowN = -1

    nlist = EMAHelper.nList(reverse = True)

    for i in range(0, len(pointsInBand)):

      if pointsInBand[i] != 0 and counter == 0:

        highNIdx = i

        counter += 1

      elif pointsInBand[i] != 0 and counter == 1:

        lowNIdx = i

        counter += 1

    if counter == 2:

      highNVal = EMAHelper.AssignNValue(df, highNIdx)

      highN = nlist[highNIdx]

      lowNVal = EMAHelper.AssignNValue(df, lowNIdx)        

      lowN = nlist[lowNIdx]

    elif counter == 1:

      highNVal = EMAHelper.AssignNValue(df, highNIdx)

      highN = nlist[highNIdx]

      lowNVal = -1

    else:

      highNVal = -1 

      lowNVal = -1

    return highN, highNVal, lowN, lowNVal

  def GetLastEMA(df, n):

    emaVal = df.iloc[-1][nToLabel[n]]

    return emaVal

  def GetMACDCrossingPairs(df) :

    crossingPairs = []

    crossingPoints = df[ df[LBL.hist] * df[LBL.hist].shift(periods = -1) < 0 ][LBL.hist].index

    for point in range(0, len(crossingPoints)):

      if df.iloc[crossingPoints[point]][LBL.hist] > 0:

        cicle = 'negative'

      else:

        cicle = 'positive'            

      crossingPairs.append((crossingPoints[point], crossingPoints[point] + 1 , cicle))  

    return crossingPairs

  def GetMACDSections(df, crossPoints):

    length = len(crossPoints)

    results = []

    for m in range(0, length):   

      cicle = crossPoints[m][2]

      start, end, size = MACDHelper.DefineSections(df, crossPoints, m, length)

      sectTuple = (start, end)

      picVal, crossLevel = MACDHelper.CicleIndi(df, cicle, sectTuple)

      directions = MACDHelper.DefineDirections(df, cicle, start, size)   

      results.append([sectTuple, picVal, cicle, crossLevel, directions])

    return results


class Digest(object):

  def EMASupport(df, refN, macdPartial):

    sectionsList = Unpack.PartialMACDData(macdPartial, opt = 'section')

    emaCountInBand = IndicatorHelper.FindEMAInBand(df, refN, sectionsList)

    highN, highNVal, lowN, lowNVal = IndicatorHelper.GetSupportEMAs(df, emaCountInBand)

    return highN, highNVal, lowN, lowNVal

  def EMARef(df, n):

    emaVal = IndicatorHelper.GetLastEMA(df, n)

    while np.isnan(emaVal):

      if n >= 200:

        n -= 100 

        emaVal = IndicatorHelper.GetLastEMA(df, n)

      elif n == 100:

        n = 50 

        emaVal = IndicatorHelper.GetLastEMA(df, n)

      elif n == 50:

        n = 20

        emaVal = IndicatorHelper.GetLastEMA(df, n)

      else:

        n = -1

        emaVal = -1

    return n, emaVal

  def RSIDeltas(df):

    rsiDeltas = df[LBL.rsi] - df[LBL.rsi].shift(periods = 1)

    return rsiDeltas

  def LastRSI(df):

    lastRSI = int(round(df[LBL.rsi][df.shape[0] - 1], 0))

    return lastRSI

  def MACD(df):

    crossPoints = IndicatorHelper.GetMACDCrossingPairs(df)

    macdDataAll = IndicatorHelper.GetMACDSections(df, crossPoints)

    return macdDataAll

  def MACDFlag(macdDataAll):

    macdDirections = MACDData.GetLastData(macdDataAll, opt = 'directions')

    macdFlag, level = IndicatorFlag.MACD(macdDirections)

    return macdFlag, level

  def MaxMin(df):

    maximun = df[LBL.hgP].max()

    minimun = df[LBL.lwP].min()

    return maximun, minimun

  def LastPrice(df, index = False):

    lastIdx = df.shape[0] - 1

    lastPrice = df.iloc[lastIdx][Indi.price]

    if not index:

      return lastPrice

    return lastPrice, lastIdx

  def RealTimeDFLastPrice(rt_df):

    lastPrice = rt_df.iloc[-1][LBL.clP]

    return lastPrice


class IndicatorFlag(object):

  def RSI(deltas):

    lowestLevel = RSI_FLAG_LEVELS[-1]

    controlLevel = RSI_FLAG_LEVELS[0]

    while controlLevel != lowestLevel:

      for level in RSI_FLAG_LEVELS:

        downIsTrue = deltas < 0 # Downs

        options = downIsTrue[-level:].value_counts().shape[0]

        for i in range(0, options):

          value = downIsTrue[-level:].value_counts().index[i]

          if value: 

            minDown = downIsTrue[-level:].value_counts()[True]

            if minDown == level:

              return True, level

      controlLevel = lowestLevel

    return False, 0

  def MACD(directions):

    if directions:

      for level in MACD_FLAG_LEVELS:

        if len(directions) > level:

          countDown = directions[-level:].count('down')

          if level == countDown:

            return True, level

    return False, 0

