from utilities.helpers import Helper


class Update():

  def Order(signalData, orderType, orderId, clientOrderId, price, executedQty, cmlQty, orderRegister):

    signalData[orderRegister][-1]['order_type'] = orderType
    signalData[orderRegister][-1]['order_id'] = orderId
    signalData[orderRegister][-1]['client_id'] = clientOrderId
    signalData[orderRegister][-1]['price'] = price
    signalData[orderRegister][-1]['executed_quantity'] = executedQty
    signalData[orderRegister][-1]['cml_quote_quantity'] = cmlQty

    return signalData

  def ErrorLog(signalData, error, orderRegister):

    previousErrorString = signalData[orderRegister][-1]['error_log']['errors']

    lastError = Helper.ParseLastOrderError(previousErrorString)

    if previousErrorString != 'NaN':

      if lastError != error:

        error = previousErrorString + ', ' + error

        signalData[orderRegister][-1]['error_log']['notify'] = True

    signalData[orderRegister][-1]['error_log']['errors'] = error

    return signalData


class SignalOrderUpdate(object):

  def BuyOrderStage(signalData, increment = 1):

    signalData['buy_order'][-1]['stage'] += increment

    return signalData

  def BuyErrorLog(signalData, error):

    signalData = Update.ErrorLog(signalData, error, 'buy_order')

    return signalData

  def BuyErrorLogNotify(signalData, flag):

    signalData['buy_order'][-1]['error_log']['notify'] = flag

    return signalData

  def BuyOrderExecutionTime(signalData, timestamp):

    signalData['buy_order'][-1]['execution_time'] = timestamp

    return signalData

  def BuyOrder(signalData, orderType, orderId, clientOrderId, price, executedQty, cmlQty):

    signalData = Update.Order(signalData, orderType, orderId, clientOrderId, price,
                              executedQty, cmlQty, 'buy_order')

    return signalData

  def BuyOrderQuantity(signalData, quantity):

    signalData['buy_order'][-1]['quantity'] = quantity

    return signalData

  def BuyOrderExecutedQty(signalData, executedQty):

    signalData['buy_order'][-1]['executed_quantity'] = executedQty
    
    return signalData

  def BuyOrderCmlQuantity(signalData, cmlQty):

    signalData['buy_order'][-1]['cml_quote_quantity'] = cmlQty

    return signalData

  def BuyOrderPrice(signalData, price):

    signalData['buy_order'][-1]['price'] = price

    return signalData

  def SellOrderExecutionTime(signalData, timestamp):

    signalData['sell_order'][-1]['execution_time'] = timestamp

    return signalData

  def SellOrder(signalData, orderType, orderId, clientOrderId, price, executedQty, cmlQty):

    signalData = Update.Order(signalData, orderType, orderId, clientOrderId, price,
                              executedQty, cmlQty, 'sell_order')

    return signalData

  def SellErrorLogNotify(signalData, flag):

    signalData['sell_order'][-1]['error_log']['notify'] = flag

    return signalData

  def SellOrderStage(signalData, increment = 1):

    signalData['sell_order'][-1]['stage'] += increment

    return signalData

  def SellErrorLog(signalData, error):

    signalData = Update.ErrorLog(signalData, error, 'sell_order')

    return signalData

  def SellOrderQuantity(signalData, quantity):

    signalData['sell_order'][-1]['quantity'] = quantity

    return signalData

  def SellOrderExecutedQty(signalData, executedQty):

    signalData['sell_order'][-1]['executed_quantity'] = executedQty

    return signalData

  def SellOrderCmlQuantity(signalData, cmlQty):

    signalData['sell_order'][-1]['cml_quote_quantity'] = cmlQty

    return signalData

  def SellOrderPrice(signalData, price):

    signalData['sell_order'][-1]['price'] = price

    return signalData

  def SwapOrderStage(signalData, increment = 1):

    signalData['swap_order'][-1]['stage'] += increment

    return signalData

  def SwapOrderExecutionTime(signalData, timestamp):

    signalData['swap_order'][-1]['execution_time'] = timestamp

    return signalData

  def SwapOrder(signalData, orderType, orderId, clientOrderId, price, executedQty, cmlQty):

    signalData = Update.Order(signalData, orderType, orderId, clientOrderId, price,
                              executedQty, cmlQty, 'swap_order')

    return signalData

  def SwapErrorLogNotify(signalData, flag):

    signalData['swap_order'][-1]['error_log']['notify'] = flag

    return signalData

  def SwapOrderPrice(signalData, price):

    signalData['swap_order'][-1]['price'] = price

    return signalData

  def SwapOrderQuantity(signalData, quantity):

    signalData['swap_order'][-1]['quantity'] = quantity

    return signalData

  def SwapOrderExecutedQty(signalData, executedQty):

    signalData['swap_order'][-1]['executed_quantity'] = executedQty

    return signalData

  def SwapOrderCmlQuantity(signalData, cmlQty):

    signalData['swap_order'][-1]['cml_quote_quantity'] = cmlQty

    return signalData

  def SwapErrorLog(signalData, error):

    signalData = Update.ErrorLog(signalData, error, 'swap_order')

    return signalData

  def SwapData(signalData, swapData):

    signalData['swap_order'] = swapData

    return signalData

class SignalOrderRead():

  def BuyOrderStage(signalData):

    status = signalData['buy_order'][-1]['stage']

    return status

  def BuyErrorLogString(signalData):

    errString = signalData['buy_order'][-1]['error_log']['errors']

    return errString

  def BuyErrorLogNotify(signalData):

    notify = signalData['buy_order'][-1]['error_log']['notify']

    return notify

  def BuyOrderQuantity(signalData):

    quantity = float(signalData['buy_order'][-1]['quantity'])

    return quantity

  def BuyOrderExecutedQty(signalData):

    executedQty = float(signalData['buy_order'][-1]['executed_quantity'])

    return executedQty

  def BuyOrderClientId(signalData):

    clientId = signalData['buy_order'][-1]['client_id']

    return clientId

  def BuyOrderPrice(signalData):

    price = float(signalData['buy_order'][-1]['price'])

    return price

  def BuyOrderCmlQuantity(signalData):

    cmlQty = float(signalData['buy_order'][-1]['cml_quote_quantity'])

    return cmlQty

  def BuyOrderId(sniffData):

    orderId = sniffData['buy_order'][-1]['order_id']

    return orderId

  def SellOrderStage(signalData):

    status = signalData['sell_order'][-1]['stage']

    return status

  def SellErrorLogString(signalData):

    errString = signalData['sell_order'][-1]['error_log']['errors']

    return errString

  def SellErrorLogNotify(signalData):

    notify = signalData['sell_order'][-1]['error_log']['notify']

    return notify

  def SellOrderClientId(signalData):

    clientId = signalData['sell_order'][-1]['client_id']

    return clientId

  def SellOrderQuantity(signalData):

    quantity = float(signalData['sell_order'][-1]['quantity'])

    return quantity

  def SellOrderExecutedQty(signalData):

    executedQty = float(signalData['sell_order'][-1]['executed_quantity'])

    return executedQty

  def SellOrderPrice(signalData):

    price = float(signalData['sell_order'][-1]['price'])

    return price

  def SellOrderCmlQuantity(signalData):

    cmlQty = float(signalData['sell_order'][-1]['cml_quote_quantity'])

    return cmlQty

  def SellOrderId(sniffData):

    orderId = sniffData['sell_order'][-1]['order_id']

    return orderId

  def SwapOrderStage(signalData):

    status = signalData['swap_order'][-1]['stage']

    return status

  def SwapErrorLogString(signalData):

    errString = signalData['swap_order'][-1]['error_log']['errors']

    return errString

  def SwapErrorLogNotify(signalData):

    notify = signalData['swap_order'][-1]['error_log']['notify']

    return notify

  def SwapOrderQuantity(signalData):

    quantity = float(signalData['swap_order'][-1]['quantity'])

    return quantity

  def SwapOrderExecutedQty(signalData):

    executedQty = float(signalData['swap_order'][-1]['executed_quantity'])

    return executedQty

  def SwapOrderClientId(signalData):

    clientId = signalData['swap_order'][-1]['client_id']

    return clientId

  def SwapOrderCmlQuantity(signalData):

    cmlQty = float(signalData['swap_order'][-1]['cml_quote_quantity'])

    return cmlQty

  def SwapOrderId(sniffData):

    orderId = sniffData['swap_order'][-1]['order_id']

    return orderId
