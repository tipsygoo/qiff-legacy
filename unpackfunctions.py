class Unpack(object):

  def Tuple(values):
    
    val1 = values[0] ; val2 = values[1]
    
    return val1, val2

  def Triplet(values):

    val1 = values[0] ; val2 = values[1] ; val3 = values[2]

    return val1, val2, val3

  def RSIResults(rsiResults):
    
    lastRSI = rsiResults[0]
    rsiDirectionFlag = rsiResults[1]
    rsiFlagLevel = rsiResults[2]

    return lastRSI, rsiDirectionFlag, rsiFlagLevel

  def EMAReferenceResults(emaRefResults):
    
    emaRefN, emaRefVal = Unpack.Tuple(emaRefResults)
    
    return emaRefN, emaRefVal

  def EMASupportResults(emaSupportResults, returnTuple = False):
    
    HighN = emaSupportResults[0]
    HighAvg = emaSupportResults[1]
    LowN = emaSupportResults[2]
    LowAvg = emaSupportResults[3]

    if not returnTuple:

      return HighN, HighAvg, LowN, LowAvg

    return (HighN, HighAvg), (LowN, LowAvg)

  def MaxMin(MaxMin):
    
    Max, Min = Unpack.Tuple(MaxMin)
    
    return Max, Min

  def MACDResults(macdResults):
    
    macdData, flagLevel = Unpack.Tuple(macdResults)

    return macdData, flagLevel

  def MACDSection(section, bySection = True):
        
    if not bySection:

      if section:
      
        startVal = section[0][0]
        startSecIdx = section[0][1]
        endVal = section[1][0]
        endSecIdx = section[1][1]

        return startVal, startSecIdx, endVal, endSecIdx
    
      return -1, -1, -1 , -1 

    else:
    
      if section:
        
        return section[0], section[1]

      return 'NaN', 'NaN'

  def PartialMACDData(macdPartial, opt = 'section'):
    
    if macdPartial:
    
      returnList = []
      
      if opt == 'picVal': 
          
        for data in macdPartial : returnList.append(data[1])
        return returnList
            
      elif opt == 'cicle':
      
        for data in macdPartial : returnList.append(data[2])
        return returnList  
              
      elif opt == 'crossLevel':
          
        for data in macdPartial : returnList.append(data[3])    
        return returnList
              
      elif opt == 'directions':

        for data in macdPartial : returnList.append(data[4])  
        return returnList
    
      elif opt == 'section':
          
        for data in macdPartial : returnList.append(data[0])
        return returnList
              
    return []

  def MACDData(macdData, opt = 'section'):
    
    if macdData:
    
        if opt == 'picVal' : return macdData[1] 
        elif opt == 'cicle' : return macdData[2]
        elif opt == 'crossLevel' : return macdData[3]
        elif opt == 'directions' : return macdData[4] 

        return macdData[0]  
        
    else:
        
        if opt == 'picVal' : return -1 
        elif opt == 'cicle' : return 'NaN'
        elif opt == 'crossLevel' : return -1
        elif opt == 'directions' : return list()

        return False 

  def Results(results):
        
    lastPrice = results[0]
    emaRefResults = results[1]
    emaSupportResults = results[2]
    rsiResults = results[3]
    macdResults = results[4]
    marketSentiment = results[5]
    MaxMin = results[6]

    return lastPrice, emaRefResults, emaSupportResults, rsiResults, macdResults, marketSentiment, MaxMin

  def RefTuple(params = []):

    if params:

      n = params[0][0]
      avg = params[0][1]

      return n, avg

    return -1, 0

  def SupportTuple(params = []):
           
    if params:
        
      if len(params) == 2:

        highN = params[0][0]
        highAvg = params[0][1]
        lowN = params[1][0]
        lowAvg = params[1][1]

      elif len(params) == 1:

        highN = params[0][0]
        highAvg = params[0][1]
        lowN = -1
        lowAvg = 0

      else:

        highN = -1
        highAvg = 0
        lowN = -1
        lowAvg = 0

      return highN, highAvg, lowN, lowAvg

    return -1, 0, -1, 0

  def Relationship(relations):

    return relations[0], relations[1], relations[2]

  def IntervalData(intervalData, param):
    
    data = {
            'cicle' : intervalData[0],
            'crossLevel' : intervalData[1],
            'macdFlag' : intervalData[2],
            'macdLevel' : intervalData[3],
            'lastRSI' : intervalData[4],
            'rsiFlag' : intervalData[5],
            'rsiLevel' : intervalData[6]
           }
    
    return data[param]

