class SniffTradeUpdate(object):

  def Status(sniffData, increment = 1):

    status = sniffData['trade']['status']

    if status < 4: 

      sniffData['trade']['status'] += increment

    return sniffData

  def StartingIndex(sniffData, index):

    sniffData['trade']['starting_index'] = index

    return sniffData

  def StartingPrice(sniffData, price):

    sniffData['trade']['starting_price'] = price

    return sniffData

  def Quantity(sniffData, quantity):

    sniffData['trade']['quantity'] = quantity

    return sniffData

  def TargetValue(sniffData, target):

    sniffData['trade']['target']['value'] = float(f'{target:.8f}')

    return sniffData

  def StopLoss(sniffData, stoploss):

    sniffData['trade']['stoplimit']['stoploss'] = float(f'{stoploss:.8f}')

    return sniffData

  def StopLimit(sniffData, limit):

    sniffData['trade']['stoplimit']['limit'] = float(f'{limit:.8f}')

    return sniffData

  def DragBackThreshold(sniffData, threshold):

    sniffData['trade']['dragback']['threshold'] = float(f'{threshold:.8f}')

    return sniffData

  def DragBackValue(sniffData, value):

    sniffData['trade']['dragback']['value'] = float(f'{value:.8f}')

    return sniffData 

  def KlinesClosed(sniffData, klines):

    sniffData['trade']['klines_closed'] = klines

    return sniffData

  def MaxMin(sniffData, maxValue, minValue):

    sniffData['trade']['max_price'] = float(f'{maxValue:.8f}')

    sniffData['trade']['min_price'] = float(f'{minValue:.8f}')

    return sniffData

  def SetTargetReached(sniffData):

    sniffData['trade']['target']['reached'] = True

    return sniffData

  def SetStopLimitReached(sniffData):

    sniffData['trade']['stoplimit']['reached'] = True

    return sniffData

  def SetDragBackReached(sniffData):

    sniffData['trade']['dragback']['reached'] = True

    return sniffData

  def Label(sniffData, label):

    sniffData['trade']['label'] = label

    return sniffData

  def SetLiveTrade(sniffData):

    sniffData['trade']['live'] = True

    return sniffData

  def TargetExitMode(sniffData, exitMode):

    sniffData['trade']['target']['exit_mode'] = exitMode

    return sniffData

class SniffTradeRead(object):

  def Status(sniffData):
  
    status = sniffData['trade']['status']
    
    return status

  def Quantity(sniffData):

    quantity = sniffData['trade']['quantity']

    return quantity

  def StartingIndex(sniffData):

    startingIndex = sniffData['trade']['starting_index']

    return startingIndex

  def StartingPrice(sniffData):

    startingPrice = sniffData['trade']['starting_price']

    return startingPrice

  def KlinesClosed(sniffData):

    klinesClosed = sniffData['trade']['klines_closed']

    return klinesClosed

  def Thresholds(sniffData):
    
    target = sniffData['trade']['target']['value']

    stopLoss = sniffData['trade']['stoplimit']['stoploss']
    
    dragBack = sniffData['trade']['dragback']['threshold']
    
    return target, stopLoss, dragBack

  def TargetReached(sniffData):

    targetReached = sniffData['trade']['target']['reached']

    return targetReached

  def StopLimitReached(sniffData):

    stopLossReached = sniffData['trade']['stoplimit']['reached']

    return stopLossReached

  def DragBackReached(sniffData):

    dragBackReached = sniffData['trade']['dragback']['reached']

    return dragBackReached

  def DragBackValue(sniffData):

    dragBackValue = sniffData['trade']['dragback']['value']

    return dragBackValue

  def AllReachedFlags(sniffData):

    targetReached = sniffData['trade']['target']['reached']
    stopLossReached = sniffData['trade']['stoplimit']['reached']
    dragBackReached = sniffData['trade']['dragback']['reached']

    return targetReached, stopLossReached, dragBackReached

  def Label(sniffData):

    label = sniffData['trade']['label'] 
    
    return label

  def PriceMaxMin(sniffData):

    Max = sniffData['trade']['max_price']

    Min = sniffData['trade']['min_price']

    return Max, Min

  def StopLimit(sniffData):

    stopLoss = sniffData['trade']['stoplimit']['stoploss']

    limitPrice = sniffData['trade']['stoplimit']['limit']

    return limitPrice, stopLoss

  def TargetValue(sniffData):

    targetPrice = sniffData['trade']['target']['value']

    return targetPrice

  def DragBackThreshold(sniffData):

    dragBackThreshold = sniffData['trade']['dragback']['threshold']

    return dragBackThreshold

  def IsLiveTrade(sniffData):

    isLiveTrade = sniffData['trade']['live']

    return isLiveTrade

  def TargetExitMode(sniffData):

    exitMode = sniffData['trade']['target']['exit_mode']

    return exitMode

