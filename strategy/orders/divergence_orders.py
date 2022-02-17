from utilities.helpers import Helper

from orders import Parse

from controllers.signals.orders import SignalOrderUpdate, SignalOrderRead

from config.pdt.strategy import ORDER_STAGE


class StageDisplacement():

  def BuyOrder(signalData, status):

    stage = SignalOrderRead.BuyOrderStage(signalData)

    if ORDER_STAGE[stage] == 'PARAMS_SET': # 1

      if status == 'NEW' or status == 'PARTIALLY_FILLED':

        signalData = SignalOrderUpdate.BuyOrderStage(signalData)

      elif status == 'FILLED':

        signalData = SignalOrderUpdate.BuyOrderStage(signalData, 2)

      else:

        signalData = SignalOrderUpdate.BuyOrderStage(signalData, 3)

    elif ORDER_STAGE[stage] == 'OPENED': # 2

      if status == 'FILLED':

        signalData = SignalOrderUpdate.BuyOrderStage(signalData)

      # elif status == 'NEW':

      #   signalData = SignalOrderUpdate.BuyOrderStage(signalData, 3)

      elif status == 'CANCELED':

        signalData = SignalOrderUpdate.BuyOrderStage(signalData, 4)

    elif ORDER_STAGE[stage] == 'CANCEL_ORDER': # 5

      if status == 'CANCELED':

        signalData = SignalOrderUpdate.BuyOrderStage(signalData)

      else:

        signalData = SignalOrderUpdate.BuyOrderStage(signalData, -3)

    return signalData

  def SellOrder(signalData, status):

    stage = SignalOrderRead.SellOrderStage(signalData)

    if ORDER_STAGE[stage] == 'PARAMS_SET': # 1

      if status == 'NEW' or status == 'PARTIALLY_FILLED':

        signalData = SignalOrderUpdate.SellOrderStage(signalData)

      elif status == 'FILLED':

        signalData = SignalOrderUpdate.SellOrderStage(signalData, 2)

      else:

        signalData = SignalOrderUpdate.SellOrderStage(signalData, 3)

    elif ORDER_STAGE[stage] == 'OPENED': # 2

      if status == 'NEW' or status == 'PARTIALLY_FILLED':

        signalData = SignalOrderUpdate.SellOrderStage(signalData, 0)

      elif status == 'FILLED':

        signalData = SignalOrderUpdate.SellOrderStage(signalData)

      elif status == 'CANCELED':

        signalData = SignalOrderUpdate.SellOrderStage(signalData, 4)

      else:

        signalData = SignalOrderUpdate.SellOrderStage(signalData, 2)

    elif ORDER_STAGE[stage] == 'CANCEL_ORDER': # 5

      if status == 'CANCELED':

        signalData = SignalOrderUpdate.SellOrderStage(signalData)

      else:

        signalData = SignalOrderUpdate.SellOrderStage(signalData, -3)

    return signalData

  def SwapOrder(signalData, status):

    stage = SignalOrderRead.SwapOrderStage(signalData)

    if ORDER_STAGE[stage] == 'PARAMS_SET': # 1

      if status == 'NEW' or status == 'PARTIALLY_FILLED':

        signalData = SignalOrderUpdate.SwapOrderStage(signalData)

      elif status == 'FILLED':

        signalData = SignalOrderUpdate.SwapOrderStage(signalData, 2)

      else:

        signalData = SignalOrderUpdate.SwapOrderStage(signalData, 3)

    elif ORDER_STAGE[stage] == 'OPENED': # 2

      if status == 'NEW' or status == 'PARTIALLY_FILLED':

        signalData = SignalOrderUpdate.SwapOrderStage(signalData, 0)

      elif status == 'FILLED':

        signalData = SignalOrderUpdate.SwapOrderStage(signalData)

      elif status == 'CANCELED':

        signalData = SignalOrderUpdate.SwapOrderStage(signalData, 4)

      else:

        signalData = SignalOrderUpdate.SwapOrderStage(signalData, 2)

    elif ORDER_STAGE[stage] == 'CANCEL_ORDER': # 5

      if status == 'CANCELED':

        signalData = SignalOrderUpdate.SwapOrderStage(signalData)

      else:

        signalData = SignalOrderUpdate.SwapOrderStage(signalData, -3)

    return signalData


class ProcessResponse():

  def BuyOrder(signalData, response):

    orderId, clientOrderId, cmlQuoteQty, executedQty, status, orderType = Parse.OrderResponse(response)

    price = f'{Helper.SafeDivision(float(cmlQuoteQty), float(executedQty)):.8f}'

    signalData = SignalOrderUpdate.BuyOrder(signalData, orderType, orderId, clientOrderId, price, executedQty, cmlQuoteQty)

    signalData = StageDisplacement.BuyOrder(signalData, status)

    return signalData

  def BuyQuery(signalData, response):

    status = Parse.OrderStatus(response)

    executedQty = Parse.OrderExeQty(response)

    cmlQuoteQty = Parse.OrderCummulativeQuoteQty(response)

    price = f'{Helper.SafeDivision(float(cmlQuoteQty), float(executedQty)):.8f}'

    signalData = SignalOrderUpdate.BuyOrderExecutedQty(signalData, executedQty)

    signalData = SignalOrderUpdate.BuyOrderCmlQuantity(signalData, cmlQuoteQty)

    signalData = SignalOrderUpdate.BuyOrderPrice(signalData, price)

    signalData = StageDisplacement.BuyOrder(signalData, status)

    return signalData

  def BuyCancel(signalData, response):

    status = Parse.OrderStatus(response)

    signalData = StageDisplacement.BuyOrder(signalData, status)

    return signalData

  def SellOrder(signalData, response):

    orderId, clientOrderId, cmlQuoteQty, executedQty, status, orderType = Parse.OrderResponse(response)

    price = f'{Helper.SafeDivision(float(cmlQuoteQty), float(executedQty)):.8f}'

    signalData = SignalOrderUpdate.SellOrder(signalData, orderType, orderId, clientOrderId, price, executedQty, cmlQuoteQty)

    signalData = StageDisplacement.SellOrder(signalData, status)

    return signalData

  def SellQuery(signalData, response):

    status = Parse.OrderStatus(response)

    executedQty = Parse.OrderExeQty(response)

    cmlQuoteQty = Parse.OrderCummulativeQuoteQty(response)

    price = f'{Helper.SafeDivision(float(cmlQuoteQty), float(executedQty)):.8f}'

    signalData = SignalOrderUpdate.SellOrderExecutedQty(signalData, executedQty)

    signalData = SignalOrderUpdate.SellOrderCmlQuantity(signalData, cmlQuoteQty)

    signalData = SignalOrderUpdate.SellOrderPrice(signalData, price)

    signalData = StageDisplacement.SellOrder(signalData, status)

    return signalData

  def SwapOrder(signalData, response):

    orderId, clientOrderId, cmlQuoteQty, executedQty, status, orderType = Parse.OrderResponse(response)

    price = f'{Helper.SafeDivision(float(cmlQuoteQty), float(executedQty)):.8f}'

    signalData = SignalOrderUpdate.SwapOrder(signalData, orderType, orderId, clientOrderId, price, executedQty, cmlQuoteQty)

    signalData = StageDisplacement.SwapOrder(signalData, status)

    return signalData

  def SwapQuery(signalData, response):

    status = Parse.OrderStatus(response)

    executedQty = Parse.OrderExeQty(response)

    cmlQuoteQty = Parse.OrderCummulativeQuoteQty(response)

    price = f'{Helper.SafeDivision(float(cmlQuoteQty), float(executedQty)):.8f}'

    signalData = SignalOrderUpdate.SwapOrderExecutedQty(signalData, executedQty)

    signalData = SignalOrderUpdate.SwapOrderCmlQuantity(signalData, cmlQuoteQty)

    signalData = SignalOrderUpdate.SwapOrderPrice(signalData, price)

    signalData = StageDisplacement.SwapOrder(signalData, status)

    return signalData

