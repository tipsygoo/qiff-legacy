from multiprocessing import Process

from indicators import Indicator
from wsfunctions import WSFunction

from labels import nToLabel


class KillProcess(object):

  def All(sniff, markets):

    print('debug: Killing all process @killEmAll')

    for market in markets:

      print('log: Forcing exit for => ' + sniff[market].name)

      sniff[market].imAlive = False


class ConstructProcess(object):

  def IndicatorsSubProcesses(market, ns, upperIndicators, isPartial):

    subProcesses = []
 
    subProcesses.append(Process(name = 'chP[' + market + '@rsi]', target = Indicator.RSI, args = [ns, upperIndicators, isPartial]))     

    subProcesses.append(Process(name = 'chP[' + market + '@macd]', target = Indicator.MACD, args = [ns, upperIndicators, isPartial]))

    for i, n in enumerate(nToLabel):

      ema = 'ema' + chr(ord('@') + 1 + i)

      name = 'chP[' + market + '@' + ema + ']'

      args = [ns, nToLabel[n], upperIndicators, isPartial]

      subProcesses.append(Process(name = name, target = Indicator.MA, args = args))  
 
    return subProcesses


class SubProcess(object):

  def GetStream(argsList):

    name = 'p[getSteam]'

    target = WSFunction.GetStream

    process = Process(name = name, target = target, args = argsList)

    return process

  def ComputeIndicators(market, ns, upperIndicators = False, isPartial = False):   

    chProcesses = ConstructProcess.IndicatorsSubProcesses(market, ns, upperIndicators, isPartial)

    for chP in chProcesses:

      chP.daemon = True

    for chP in chProcesses:

      chP.start()       

    for chP in chProcesses:

      chP.join()

