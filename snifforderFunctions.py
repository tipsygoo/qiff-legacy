from utilities.helpers import Helper


class SniffOrderUpdate(object):

  def AddSellOrderRegister(sniffData):

    carryingStatus = sniffData['sell_order'][-1]['status']
    carryingErrorLog = sniffData['sell_order'][-1]['error_log']

    sniffData['sell_order'].append({
                                    'status' : carryingStatus,
                                    'target' : '-1',
                                    'trailing' : False,
                                    'previous_target' : '-1',
                                    'order_type' : 'NaN',
                                    'order_list_id' : 'NaN',
                                    'client_list_id' : 'NaN',
                                    'order_limit_id' : 'NaN',
                                    'client_limit_id' : 'NaN',
                                    'limit_type' : 'NaN',
                                    'limit_status' : 'NaN',
                                    'price' : '-1',
                                    'limit_exe_qty' : '-1',
                                    'order_stop_id' : 'NaN',
                                    'client_stop_id' : 'NaN',
                                    'stop_type' : 'NaN',
                                    'stop_status' : 'NaN',
                                    'stop' : '-1',
                                    'limit' : '-1',
                                    'stop_exe_qty' : '-1',
                                    'cancel_id' : 'NaN',
                                    'execution_time' : 'NaN',
                                    'error_log' : carryingErrorLog
                                  })

    return sniffData

  def OrderStatus(sniffData, increment = 1):
    
    buyStatus = sniffData['buy_order'][-1]['status']

    if buyStatus < 4: 
        
      sniffData['buy_order'][-1]['status'] += increment

      return sniffData
        
    elif buyStatus == 4: 
  
      sniffData['sell_order'][-1]['status'] += increment
      
      return sniffData

    else:

      return sniffData

  def BuyOrder(sniffData, orderType, orderId, clientOrderId, price, executedQty):
    
    sniffData['buy_order'][-1]['order_type'] = orderType

    sniffData['buy_order'][-1]['order_id'] = orderId

    sniffData['buy_order'][-1]['client_id'] = clientOrderId
    
    sniffData['buy_order'][-1]['price'] = price
    
    sniffData['buy_order'][-1]['executed_quantity'] = executedQty
    
    return sniffData

  def BuyErrorLog(sniffData, error):

    previousErrorString = sniffData['buy_order'][-1]['error_log']['errors']

    lastError = Helper.ParseLastOrderError(previousErrorString)

    if previousErrorString != 'NaN':

      if lastError != error:

        error = previousErrorString + ', ' + error

        sniffData['buy_order'][-1]['error_log']['notify'] = True

    sniffData['buy_order'][-1]['error_log']['errors'] = error

    return sniffData

  def BuyErrorLogNotify(sniffData, flag):

    sniffData['buy_order'][-1]['error_log']['notify'] = flag

    return sniffData

  def BuyOrderQuantity(sniffData, executedQty):

    sniffData['buy_order'][-1]['executed_quantity'] = executedQty
    
    return sniffData

  def BuyOrderPrice(sniffData, price):

    sniffData['buy_order'][-1]['price'] = price

    return sniffData

  def SetBuyOrderExecutionTime(sniffData, timeStamp):

    sniffData['buy_order'][-1]['execution_time'] = timeStamp

    return sniffData

  def SellTarget(sniffData, targetPrice):
    
    sniffData['sell_order'][-1]['target'] = targetPrice
    
    return sniffData

  def SellOrder(sniffData, orderType, orderId, clientOrderId, targetPrice, executedQty, status):
    
    sniffData['sell_order'][-1]['order_type'] = orderType

    sniffData['sell_order'][-1]['order_list_id'] = orderId

    sniffData['sell_order'][-1]['client_list_id'] = clientOrderId

    sniffData['sell_order'][-1]['price'] = targetPrice

    sniffData['sell_order'][-1]['limit_exe_qty'] = executedQty

    sniffData['sell_order'][-1]['limit_status'] = status

    return sniffData

  def SellErrorLog(sniffData, error):

    previousErrorString = sniffData['sell_order'][-1]['error_log']['errors']

    lastError = Helper.ParseLastOrderError(previousErrorString)

    if previousErrorString != 'NaN':

      if lastError != error:

        error = previousErrorString + ', ' + error

        sniffData['sell_order'][-1]['error_log']['notify'] = True

    sniffData['sell_order'][-1]['error_log']['errors'] = error

    return sniffData

  def SellErrorLogNotify(sniffData, flag):

    sniffData['sell_order'][-1]['error_log']['notify'] = flag

    return sniffData

  def SellOrderPrice(sniffData, price):

    sniffData['sell_order'][-1]['price'] = price
    
    return sniffData

  def SellOrderLimitQty(sniffData, executedQty):
    
    sniffData['sell_order'][-1]['limit_exe_qty'] = executedQty
    
    return sniffData

  def SellOrderLimitStatus(sniffData, status):

    sniffData['sell_order'][-1]['limit_status'] = status

    return sniffData

  def SellOrderStopQty(sniffData, executedQty):
    
    sniffData['sell_order'][-1]['stop_exe_qty'] = executedQty
    
    return sniffData

  def SellOrderLimitLossPrice(sniffData, price):

    sniffData['sell_order'][-1]['limit'] = price

    return sniffData

  def SellOrderStopStatus(sniffData, status):

    sniffData['sell_order'][-1]['stop_status'] = status

    return sniffData

  def OcoSellOrder(sniffData, orderType, orderListId, clientListOrderId):

    sniffData['sell_order'][-1]['order_type'] = orderType

    sniffData['sell_order'][-1]['order_list_id'] = orderListId

    sniffData['sell_order'][-1]['client_list_id'] = clientListOrderId

    return sniffData

  def OcoLimitReport(sniffData, kind, orderId, clientOrderId, limitPrice, exeQty, status):

    sniffData['sell_order'][-1]['limit_type'] = kind

    sniffData['sell_order'][-1]['order_limit_id'] = orderId

    sniffData['sell_order'][-1]['client_limit_id'] = clientOrderId

    sniffData['sell_order'][-1]['price'] = limitPrice

    sniffData['sell_order'][-1]['limit_exe_qty'] = exeQty

    sniffData['sell_order'][-1]['limit_status'] = status

    return sniffData

  def OcoStopLossReport(sniffData, kind, orderId, clientOrderId, limitPrice, stopPrice, exeQty, status):

    sniffData['sell_order'][-1]['stop_type'] = kind

    sniffData['sell_order'][-1]['order_stop_id'] = orderId

    sniffData['sell_order'][-1]['client_stop_id'] = clientOrderId

    sniffData['sell_order'][-1]['stop'] = stopPrice

    sniffData['sell_order'][-1]['limit'] = limitPrice

    sniffData['sell_order'][-1]['stop_exe_qty'] = exeQty

    sniffData['sell_order'][-1]['stop_status'] = status

    return sniffData

  def SellOrderCancelId(sniffData, Id):
    
    sniffData['sell_order'][-1]['cancel_id'] = Id

    return sniffData

  def SetSellOrderTrailing(sniffData):

    sniffData['sell_order'][-1]['trailing'] = True
    
    return sniffData

  def SellOrderType(sniffData, orderType):

    sniffData['sell_order'][-1]['order_type'] = orderType

    return sniffData

  def SellOrderPreviousTarget(sniffData, target):

    sniffData['sell_order'][-1]['previous_target'] = target

    return sniffData

  def SellOrderLimits(sniffData, targetPrice, stopLoss, limitPrice):
    
    sniffData['sell_order'][-1]['price'] = targetPrice

    sniffData['sell_order'][-1]['stop'] = stopLoss
    
    sniffData['sell_order'][-1]['limit'] = limitPrice
    
    return sniffData

  def SetSellOrderExecutionTime(sniffData, timeStamp):

    sniffData['sell_order'][-1]['execution_time'] = timeStamp

    return sniffData

class SniffOrderRead(object):

  def BuyOrderStatus(sniffData):
    
    status = sniffData['buy_order'][-1]['status']

    return status

  def SellOrderStatus(sniffData):
    
    status = sniffData['sell_order'][-1]['status']

    return status

  def BuyOrderClientId(sniffData):

    clientId = sniffData['buy_order'][-1]['client_id']

    return clientId

  def BuyOrderId(sniffData):

    orderId = sniffData['buy_order'][-1]['order_id']

    return orderId

  def BuyOrderPrice(sniffData):

    price = float(sniffData['buy_order'][-1]['price'])

    return price

  def BuyOrderExecutedQty(sniffData):

    executedQty = float(sniffData['buy_order'][-1]['executed_quantity'])

    return executedQty

  def BuyOrderExecutionTime(sniffData):

    timeStamp = sniffData['buy_order'][-1]['execution_time']

    return timeStamp

  def SellOrderTarget(sniffData):

    sellTarget = float(sniffData['sell_order'][-1]['target'])

    return sellTarget

  def SellOrderClientListId(sniffData):

    clientListId = sniffData['sell_order'][-1]['client_list_id']

    return clientListId

  def SellOrderType(sniffData):

    orderType = sniffData['sell_order'][-1]['order_type']

    return orderType

  def SellOrderRegistries(sniffData):

    registries = len(sniffData['sell_order'])

    return registries

  def PreviousSellOrderTarget(sniffData):

    previousTarget = float(sniffData['sell_order'][-2]['target'])

    return previousTarget

  def PreviousSellOrderPreviousTarget(sniffData):

    previousPreviousTarget = float(sniffData['sell_order'][-2]['previous_target'])

    return previousPreviousTarget

  def SellOrderStopLoss(sniffData):

    stopLoss = float(sniffData['sell_order'][-1]['stop'])

    return stopLoss

  def OcoSellOrderLimits(sniffData):
    
    price = float(sniffData['sell_order'][-1]['price'])

    stopLoss = float(sniffData['sell_order'][-1]['stop'])
    
    stopLimitPrice = float(sniffData['sell_order'][-1]['limit'])
    
    return price, stopLoss, stopLimitPrice

  def SellOrderPrice(sniffData):

    sellPrice = float(sniffData['sell_order'][-1]['price'])

    return sellPrice

  def SellOrderLimitLossPrice(sniffData):

    sellLimitPrice = float(sniffData['sell_order'][-1]['limit'])

    return sellLimitPrice

  def SellOrderTrailing(sniffData):

    trailing = sniffData['sell_order'][-1]['trailing']

    return trailing

  def SellOrderLimitExeQty(sniffData):

    limitExecutedQty = float(sniffData['sell_order'][-1]['limit_exe_qty'])

    return limitExecutedQty

  def SellOrderStopExeQty(sniffData):

    stopExecutedQty = float(sniffData['sell_order'][-1]['stop_exe_qty'])

    return stopExecutedQty

  def BuyErrorLog(sniffData):

    errDict = sniffData['buy_order'][-1]['error_log']

    return errDict

  def BuyErrorLogString(sniffData):

    errString = sniffData['buy_order'][-1]['error_log']['errors']

    return errString

  def BuyErrorLogNotify(sniffData):

    notify = sniffData['buy_order'][-1]['error_log']['notify']

    return notify

  def SellErrorLog(sniffData):

    errDict = sniffData['sell_order'][-1]['error_log']

    return errDict

  def SellErrorLogString(sniffData):

    errString = sniffData['sell_order'][-1]['error_log']['errors']

    return errString

  def SellErrorLogNotify(sniffData):

    notify = sniffData['sell_order'][-1]['error_log']['notify']

    return notify

  def SellOrderListId(sniffData):

    sellListId = sniffData['sell_order'][-1]['order_list_id']

    return sellListId

  def SellOrderIds(sniffData):

    listId = int(sniffData['sell_order'][-1]['order_list_id'])
    limitId = int(sniffData['sell_order'][-1]['order_limit_id'])
    stopId = int(sniffData['sell_order'][-1]['order_stop_id'])

    return listId, limitId, stopId
  
  def SellOrderClientIds(sniffData):

    listId = sniffData['sell_order'][-1]['client_list_id']
    limitId = sniffData['sell_order'][-1]['client_limit_id']
    stopId = sniffData['sell_order'][-1]['client_stop_id']

    return listId, limitId, stopId

  def SellOrderLimitId(sniffData):

    sellLimitId = sniffData['sell_order'][-1]['order_limit_id']

    return sellLimitId

  def SellOrderStopId(sniffData):

    sellStopId = sniffData['sell_order'][-1]['order_stop_id']

    return sellStopId

  def SellOrderExecutionTime(sniffData):

    timeStamp = sniffData['sell_order'][-1]['execution_time']

    return timeStamp

