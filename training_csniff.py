import json

from utilities.helpers import Stamp
from utilities.formatting import Text

from filemanager import listDir

from baseindicator import BaseIndicator

from training_filemanager import TrainingFolderHandling

from config.exchange.binance import TRADING_FEE

from config.training.directories import ACTIVE_CSNIFF_PATH
from config.training.trade import PROFIT_MARGIN, STOP_LOSS_MARGIN, DRAG_BACK_MARGIN


class CompactSniff(object):

  def __init__():
    pass

  def Construct(market, percent):

    csniff = { market : {
                         'time_created' : Stamp.Create(), 
                         'time_finished' : 'NaN',
                         'status' : 0,
                         'price' : 0,
                         'market_change' : percent,
                         'target' : {
                                     'price' : -1,
                                     'flag' : False,
                                     'time_reached' : 0
                                    },
                         'stop_loss' : {
                                         'price' : -1,
                                         'limit' : -1,
                                         'flag' : False,
                                         'time_reached' : 0
                                        },
                         'drag_back' : {
                                        'price' : -1,
                                        'flag' : False,
                                        'time_reached' : 0
                                       },
                         'base_data' : {},
                         'klines' : 0,
                         'label' : 'NaN'   
                        }
             }

    return csniff

  def SaveNew(market, csniff):

    TrainingFolderHandling.CreateCSniffFolder(market)

    path = ACTIVE_CSNIFF_PATH + '/' + market + '/'
    # path = os.getcwd() + '/training/csniffers/' + market + '/'

    filename = market + '.json'

    try:

      dump = json.dumps(csniff)

      with open(path + filename, 'w') as f:

        f.write(dump)

        return True

    except Exception as e:

      print('error: Could not save csniff ' + market)
      print(str(e))

      return False

  def SaveUpdate(market, csniff):

    path = ACTIVE_CSNIFF_PATH + '/' + market + '/'
    # path = os.getcwd() + '/training/csniffers/' + market + '/'

    filename = market + '.json'

    try:

      dump = json.dumps(csniff)

      with open( path + filename, 'w' ) as f:

        f.write(dump)

        return True

    except Exception as e:

      print('error: Could not save csniff ' + market)
      print(Text.RED + str(e) + Text.END)

      return False

  def Read(market):

    path = ACTIVE_CSNIFF_PATH + '/' + market + '/'
    # path = os.getcwd() + '/training/csniffers/' + market + '/'

    fileName = market + '.json'

    try:

      with open(path + fileName) as f:

        jsonData = json.load(f)

      return jsonData

    except Exception as e:

      print('error: Could not open csniff ' + fileName)
      print(Text.RED + str(e) + Text.END)

      return False

  def ListActive():

    csniffList = listDir(ACTIVE_CSNIFF_PATH)

    return csniffList

  def Load(market):

    activeMarkets = CompactSniff.ListActive()

    if market in activeMarkets:

      csniffJson = CompactSniff.Read(market)

      if csniffJson:

        return csniffJson[market]

    return False

  def ComputeThresholds(csniff):

    price = csniff['price']

    target = price * (1 + PROFIT_MARGIN + 2 * TRADING_FEE)

    stopLoss = price * (1 - STOP_LOSS_MARGIN + 2 * TRADING_FEE)

    limit = price * (1 - STOP_LOSS_MARGIN - 8 * TRADING_FEE)
    
    dragBack = stopLoss * (1 - DRAG_BACK_MARGIN)
    
    return target, stopLoss, limit, dragBack

class CompactSniffRead(object):

  def __init__():
    pass

  def Status(csniff):

    return csniff['status']

  def Klines(csniff):

    return csniff['klines']

  def Thresholds(csniff):

    target = csniff['target']['price']

    stopLoss = csniff['stop_loss']['price']

    dragBack = csniff['drag_back']['price']

    return target, stopLoss, dragBack

  def TargetFlag(csniff):

    return csniff['target']['flag']

  def TargetTime(csniff):

    return csniff['target']['time_reached']

  def StopLossFlag(csniff):

    return csniff['stop_loss']['flag']

  def StopLossTime(csniff):

    return csniff['stop_loss']['time_reached']

  def DragBackFlag(csniff):

    return csniff['drag_back']['flag']

  def DragBackTime(csniff):

    return csniff['drag_back']['time_reached']

class CompactSniffUpdate(object):

  def __init__():
    pass

  def Price(csniff, price):

    csniff['price'] = price

    return csniff

  def Status(csniff, increment = 1):

    currentStatus = csniff['status']

    csniff['status'] = currentStatus + increment

    return csniff

  def Thresholds(csniff, target, stopLoss, limit, dragBack):

    csniff['target']['price'] = target
    csniff['stop_loss']['price'] = stopLoss
    csniff['stop_loss']['limit'] = limit
    csniff['drag_back']['price'] = dragBack

    return csniff

  def Klines(csniff, klines):

    csniff['klines'] = klines

    return csniff

  def Label(csniff, label):

    csniff['label'] = label
    
    return csniff

class CompactSniffSet(object):

  def __init__():
    pass

  def TargetFlag(csniff):

    csniff['target']['flag'] = True
    csniff['target']['time_reached'] = Stamp.Create()

  def StopLossFlag(csniff):

    csniff['stop_loss']['flag'] = True
    csniff['stop_loss']['time_reached'] = Stamp.Create()

  def DragBackFlag(csniff):

    csniff['drag_back']['flag'] = True
    csniff['drag_back']['time_reached'] = Stamp.Create()

  def EndTime(csniff):

    csniff['time_finished'] = Stamp.Create()

    return csniff

  def BaseData(csniff):

    baseData = BaseIndicator.Read('BTCUSDT')

    csniff['base_data'] = baseData
    
    return csniff
