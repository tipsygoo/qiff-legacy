from datetime import datetime as dt

from topassets import TopObject

from jsonobjects import JsonObjects


class Strategy(object):

  def InitObject():

    strategyData = JsonObjects.Load('strategy')

    return strategyData

  # def ReadLastTimeStamp():

  #   strategyData = Strategy.InitObject()

  #   lastTimeStamp = strategyData['last_tops']['time_stamp']

  #   return lastTimeStamp

  # def ReadCurrentTimeStamp():

  #   topData = JsonObjects.Load('top')

  #   currentTimeStamp = topData['top_assets'][-1]['timestamp']

  #   return currentTimeStamp

  def ReadIndicatorsProgressFlag():

    strategyData = Strategy.InitObject()

    flag = strategyData['market_indi_in_progress']

    return flag

  def UpdateTimeStamp(currentTimeStamp):

    strategyData = Strategy.InitObject()

    strategyData['last_tops']['time_stamp'] = currentTimeStamp

    return strategyData

  def UpdateIndicatorsProgressFlag(flag):

    strategyData = Strategy.InitObject()

    strategyData['market_indi_in_progress'] = flag

    return strategyData

  def ReadCurrentSniffers():

    strategyData = Strategy.InitObject()

    n = strategyData['running_sniffers']

    return n

  def UpdateCurrentSniffers(n):

    strategyData = Strategy.InitObject()

    strategyData['running_sniffers'] = n

    return strategyData

  # def CompareTimeStamps():

  #   lastTimeStamp = Strategy.ReadLastTimeStamp()

  #   currentTimeStamp = Strategy.ReadCurrentTimeStamp()

  #   if lastTimeStamp != currentTimeStamp:

  #     strategyData = Strategy.UpdateTimeStamp(currentTimeStamp)

  #     JsonObjects.Save(strategyData, 'strategy')

  #     return True

  #   return False

  # def TopAssetsExplorationDeltaTime():

  #   now = dt.now()

  #   lastExplorationTime = dt.fromtimestamp(TopObject.TimeStamp()/1000)

  #   delta = now - lastExplorationTime

  #   return delta

