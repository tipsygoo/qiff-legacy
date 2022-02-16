import os

from utilities.helpers import Stamp
from utilities.formatting import Text

path = os.getcwd() + '/logs/'

filename = 'trade'

class BotLog(object):

  def __init__(self):
    pass

  def Save(newLine, market, writeMode):
    
    filename = str(Stamp.LogDate()) + '.log'
  
    try:

      with open(path + filename, writeMode) as f:

        f.write(newLine)
          
    except Exception as e:
        
      if writeMode == 'w':

        print(Text.RED + 'error: Save log file failed: ' + market + Text.END)

      elif writeMode == 'a':

        print(Text.RED + 'error: Create log file failed: ' + market + Text.END)
      
      print(str(e))

  def GetLogFiles():

    logsList = os.listdir('logging')

    return logsList

  def Logging(market):
    
    #logging(market, marketData, marketLevel, aboveData, aboveLevels)

    logName = market + '.log'

    newLine = 'Test Line ' + str(Stamp.Create()) + '\n'
    
    if logName in getLogsList() :
      
      saveLog(newLine, market, 'a')

    else:
      
      saveLog(newLine, market, 'w')
