# from fileexplorer import Load
from filemanagement import JsonFile

from config import baseIndicatorsFolder, baseMarket, baseIntervals


def arrangeBaseData(baseData):

  for baseInterval in baseIntervals:

    rsiLastValue = baseData['intervals'][baseInterval]['indicators']['rsi']['last_value']
    rsiDirection = baseData['intervals'][baseInterval]['indicators']['rsi']['direction_flag']['level']

    rsiDict = { 'last_value' : rsiLastValue, 'direction' : rsiDirection }

    baseData['intervals'][baseInterval]['indicators']['rsi'] = rsiDict

    macdCicle = baseData['intervals'][baseInterval]['indicators']['macd']['cicle']
    macdCrossLevel = baseData['intervals'][baseInterval]['indicators']['macd']['cross_level']
    macdDirection = baseData['intervals'][baseInterval]['indicators']['macd']['direction_flag']['level']

    macdDict = { 'cicle' : macdCicle, 'cross_level' : macdCrossLevel, 'direction' : macdDirection }

    baseData['intervals'][baseInterval]['indicators']['macd'] = macdDict

    ## __NORMALIZED DATA__
  
    normRsiLastValue = baseData['intervals'][baseInterval]['normalization']['indicators']['rsi']['last_value']
    normRsiDirection = baseData['intervals'][baseInterval]['normalization']['indicators']['rsi']['direction_flag']['level']

    rsiDict = { 'last_value' : normRsiLastValue, 'direction' : normRsiDirection }

    baseData['intervals'][baseInterval]['normalization']['indicators']['rsi'] = rsiDict

    macdCicle = baseData['intervals'][baseInterval]['normalization']['indicators']['macd']['cicle']
    macdCrossLevel = baseData['intervals'][baseInterval]['normalization']['indicators']['macd']['cross_level']
    macdDirection = baseData['intervals'][baseInterval]['normalization']['indicators']['macd']['direction_flag']['level']

    macdDict = { 'cicle' : macdCicle, 'cross_level' : macdCrossLevel, 'direction' : macdDirection }

    baseData['intervals'][baseInterval]['normalization']['indicators']['macd'] = macdDict

  return baseData

class BaseData(object):

  def Get():

    fileName = baseMarket + '.json'

    baseDict = JsonFile.Load(fileName, baseIndicatorsFolder)

    baseData = arrangeBaseData(baseDict[baseMarket])

    return baseData

