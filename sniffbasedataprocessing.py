from filemanager import JsonFile

from config.directories.cft import BASE_INDICATORS_FOLDER
from config.indicators.cft import BASE_INTERVALS
from config.assets.cft import BASE_MARKET


def arrangeBaseData(baseData):

  for baseInterval in BASE_INTERVALS:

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

    fileName = BASE_MARKET + '.json'

    baseDict = JsonFile.Load(fileName, BASE_INDICATORS_FOLDER)

    baseData = arrangeBaseData(baseDict[BASE_MARKET])

    return baseData

