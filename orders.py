from datetime import datetime as dt

from helpers import Helper

from snifforderFunctions import SniffOrderUpdate, SniffOrderRead


class OrderId(object):

  def Generate(market, side, tipo):

    clientOrderId = market + dt.today().strftime('%Y%m%d%H%M%S') + side + '_' + tipo

    return clientOrderId

  def GenerateOcoList(market, side):

    listOrderId = 'LS' + '_' + market + dt.today().strftime('%Y%m%d%H%M%S') + side + '_' + 'OCO'

    limitOrderId = 'LM' + '_' + market + dt.today().strftime('%Y%m%d%H%M%S') + side + '_' + 'OCO'

    stopOrderId = 'ST' + '_' + market + dt.today().strftime('%Y%m%d%H%M%S') + side + '_' + 'OCO'

    return listOrderId, limitOrderId, stopOrderId

  def GenerateCancel(market):

    clientOrderId = market + dt.today().strftime('%Y%m%d%H%M%S') + 'CANCEL'

    return clientOrderId


class Order(object):

  def UpdateBuyStatus(sniffData, status):

    currentStatus = SniffOrderRead.BuyOrderStatus(sniffData)

    if status == 'NEW' or status == 'PARTIALLY_FILLED':

      if currentStatus == 2:

        sniffData = SniffOrderUpdate.OrderStatus(sniffData)          ## OPEN (3)

    elif status == 'FILLED':

      if currentStatus == 3:

        sniffData = SniffOrderUpdate.OrderStatus(sniffData)          ## FILLED (4)

      else:

        sniffData = SniffOrderUpdate.OrderStatus(sniffData, 2)       ## FILLED (4)

    else:

      if currentStatus == 3:

        sniffData = SniffOrderUpdate.OrderStatus(sniffData, 2)       ## REJECTED/EXPIRED (5)

      else:

        sniffData = SniffOrderUpdate.OrderStatus(sniffData, 3)       ## REJECTED/EXPIRED (5)

    return sniffData

  def UpdateSellStatus(sniffData, status):

    currentStatus = SniffOrderRead.SellOrderStatus(sniffData)

    if status == 'NEW' or status == 'PARTIALLY_FILLED':

      if currentStatus == 1 or currentStatus == 8:

        sniffData = SniffOrderUpdate.OrderStatus(sniffData)          ## OPEN/SNIFFING (2) || REOPEN (9)

      elif currentStatus == 2:

        sniffData = SniffOrderUpdate.OrderStatus(sniffData, 3)       ## REQUEST SUBMITED (5)

    elif status == 'FILLED':

      if currentStatus == 9:

        sniffData = SniffOrderUpdate.OrderStatus(sniffData, -6)      ## FILLED (3)

      elif currentStatus == 8:

        sniffData = SniffOrderUpdate.OrderStatus(sniffData, -5)      ## FILLED (3)

      elif currentStatus == 5:

        sniffData = SniffOrderUpdate.OrderStatus(sniffData, -2)      ## FILLED (3)

      elif currentStatus == 2: 

        sniffData = SniffOrderUpdate.OrderStatus(sniffData)          ## FILLED (3)

    elif status == 'CANCELED':

      if currentStatus == 9:
      
        sniffData = SniffOrderUpdate.OrderStatus(sniffData, -3)      ## CANCEL CONFIRMED (6)

      if currentStatus == 5:

        sniffData = SniffOrderUpdate.OrderStatus(sniffData)          ## CANCEL CONFIRMED (6)

      elif currentStatus == 2:

        sniffData = SniffOrderUpdate.OrderStatus(sniffData, 4)       ## CANCEL CONFIRMED (6)

    else:
      
      if currentStatus == 9:

        sniffData = SniffOrderUpdate.OrderStatus(sniffData, -5)      ## REJECTED/EXPIRED (4)

      elif currentStatus == 8:

        sniffData = SniffOrderUpdate.OrderStatus(sniffData, -4)      ## REJECTED/EXPIRED (4)

      elif currentStatus == 5:

        sniffData = SniffOrderUpdate.OrderStatus(sniffData, -1)      ## REJECTED/EXPIRED (4)

      elif currentStatus == 2:

        sniffData = SniffOrderUpdate.OrderStatus(sniffData, 2)       ## REJECTED/EXPIRED (4)

      elif currentStatus == 1:
        
        sniffData = SniffOrderUpdate.OrderStatus(sniffData, 3)       ## REJECTED/EXPIRED (4)
    
    return sniffData


class Parse(object):

  def OrderResponse(response):
    
    orderId = response['orderId']    
    clientOrderId = response['clientOrderId']
    executedQty = response['executedQty']
    cmlQuoteQty = response['cummulativeQuoteQty']
    status = response['status']
    orderType = response['type']

    return orderId, clientOrderId, cmlQuoteQty, executedQty, status, orderType

  def OrderStatus(response):

    status = response['status']

    return status

  def OrderExeQty(response):

    executedQty = response['executedQty']

    return executedQty

  def OrderCummulativeQuoteQty(response):

    cmlQuoteQty = response['cummulativeQuoteQty']

    return cmlQuoteQty

  def OrderCancel(response):

    status = response['status']
    executedQty= response['executedQty']
    clientOrderId = response['clientOrderId']

    return status, executedQty, clientOrderId

  def OcoMain(response):

    orderListId = response['orderListId']
    contingencyType = response['contingencyType']
    listOrderStatus = response['listOrderStatus']
    listClientOrderId = response['listClientOrderId']
    orderReports = response['orderReports']

    return orderListId, contingencyType, listOrderStatus, listClientOrderId, orderReports

  def OcoQuery(response):

    Ids = []

    status = response['listOrderStatus']

    for order in response['orders']:

      Ids.append(order['clientOrderId'])

    return status, Ids

  def OcoReport(report):

    ordertype = report['type']
    orderId = report['orderId']
    clientOrderId = report['clientOrderId']
    executedQty = report['executedQty']
    status = report['status']
    price = report['price']

    if ordertype != 'STOP_LOSS_LIMIT':

      return ordertype, orderId, clientOrderId, executedQty, status, price

    else:

      stopPrice = report['stopPrice']

      return ordertype, orderId, clientOrderId, executedQty, status, stopPrice, price

  def OcoOrders(response):
    
    orderId = response['orderId']    
    clientOrderId = response['clientOrderId']
    price = response['price']
    executedQty = response['executedQty']
    cmlQuoteQty = response['cummulativeQuoteQty']
    status = response['status']
    orderType = response['type']

    return orderId, clientOrderId, price, cmlQuoteQty, executedQty, status, orderType


class ProcessResponse(object):

  def BuyOrder(sniffData, response):

    orderId, clientOrderId, cmlQuoteQty, executedQty, status, orderType = Parse.OrderResponse(response)

    price = f'{Helper.SafeDivision(float(cmlQuoteQty), float(executedQty)):.8f}'
    
    sniffData = SniffOrderUpdate.BuyOrder(sniffData, orderType, orderId, clientOrderId, price, executedQty)

    sniffData = Order.UpdateBuyStatus(sniffData, status)

    return sniffData

  def BuyQuery(sniffData, response):

    status = Parse.OrderStatus(response)

    executedQty = Parse.OrderExeQty(response)

    cmlQuoteQty = Parse.OrderCummulativeQuoteQty(response)

    price = f'{Helper.SafeDivision(float(cmlQuoteQty), float(executedQty)):.8f}'

    sniffData = SniffOrderUpdate.BuyOrderQuantity(sniffData, executedQty)

    sniffData = SniffOrderUpdate.BuyOrderPrice(sniffData, price)

    sniffData = Order.UpdateBuyStatus(sniffData, status)

    return sniffData

  def SellOrder(sniffData, response):

    orderId, clientOrderId, cmlQuoteQty, executedQty, status, orderType = Parse.OrderResponse(response)

    price = f'{Helper.SafeDivision(float(cmlQuoteQty), float(executedQty)):.8f}'

    sniffData = SniffOrderUpdate.SellOrder(sniffData, orderType, orderId, clientOrderId, price, executedQty, status)

    sniffData = Order.UpdateSellStatus(sniffData, status)

    return sniffData

  def SellQuery(sniffData, response):

    status = Parse.OrderStatus(response)

    executedQty = Parse.OrderExeQty(response)

    cmlQuoteQty = Parse.OrderCummulativeQuoteQty(response)

    price = f'{Helper.SafeDivision(float(cmlQuoteQty), float(executedQty)):.8f}'
    
    sniffData = SniffOrderUpdate.SellOrderPrice(sniffData, price)

    sniffData = SniffOrderUpdate.SellOrderLimitQty(sniffData, executedQty)

    sniffData = SniffOrderUpdate.SellOrderLimitStatus(sniffData, status)

    sniffData = Order.UpdateSellStatus(sniffData, status)

    return sniffData

  def SellCancel(sniffData, response):

    status, executedQty, cancelId = Parse.OrderCancel(response)

    sniffData = SniffOrderUpdate.SellOrderLimitQty(sniffData, executedQty)

    sniffData = SniffOrderUpdate.SellOrderCancelId(sniffData, cancelId)

    sniffData = SniffOrderUpdate.SellOrderLimitStatus(sniffData, status)

    sniffData = Order.UpdateSellStatus(sniffData, status)

    return sniffData

  def SellOcoOrder(sniffData, response):

    orderListId, contingencyType, listOrderStatus, listClientOrderId, orderReports = Parse.OcoMain(response)

    sniffData = SniffOrderUpdate.OcoSellOrder(sniffData, contingencyType, orderListId, listClientOrderId)

    stopStatus = ''; limitStatus = ''

    for report in orderReports:

      if report['type'] != 'STOP_LOSS_LIMIT':

        ordertype, orderId, clientOrderId, executedQty, status, price = Parse.OcoReport(report)

        sniffData = SniffOrderUpdate.OcoLimitReport(
                                                    sniffData,
                                                    ordertype,
                                                    orderId,
                                                    clientOrderId,
                                                    price,
                                                    executedQty,
                                                    status
                                                    )

        limitStatus = status
      
      else:

        ordertype, orderId, clientOrderId, executedQty, status, stopPrice, price = Parse.OcoReport(report)

        sniffData = SniffOrderUpdate.OcoStopLossReport(
                                                        sniffData,
                                                        ordertype,
                                                        orderId,
                                                        clientOrderId,
                                                        price,
                                                        stopPrice,
                                                        executedQty,
                                                        status
                                                      )

        stopStatus = status

    sellStatus = ocoSellOrderStatusDiscrimination(stopStatus, limitStatus)

    sniffData = Order.UpdateSellStatus(sniffData, sellStatus)

    return sniffData

  def SellOcoQuery(response):

    status, clientIds = Parse.OcoQuery(response)

    return status, clientIds

  def SellOcoQueryOrders(sniffData, responses):

    limitStatus = '' ; stopStatus = ''

    for response in responses:

      orderId, clientOrderId, price, cmlQuoteQty, executedQty, status, orderType = Parse.OcoOrders(response)

      if status == 'FILLED':
        
        price = f'{Helper.SafeDivision(float(cmlQuoteQty), float(executedQty)):.8f}'

      if orderType != 'STOP_LOSS_LIMIT':

        sniffData = SniffOrderUpdate.SellOrderPrice(sniffData, price)

        sniffData = SniffOrderUpdate.SellOrderLimitQty(sniffData, executedQty)

        sniffData = SniffOrderUpdate.SellOrderLimitStatus(sniffData, status)

        limitStatus = status

      else:

        sniffData = SniffOrderUpdate.SellOrderStopQty(sniffData, executedQty)

        sniffData = SniffOrderUpdate.SellOrderLimitLossPrice(sniffData, price)

        sniffData = SniffOrderUpdate.SellOrderStopStatus(sniffData, status)

        stopStatus = status

    sellStatus = ocoSellOrderStatusDiscrimination(stopStatus, limitStatus)

    sniffData = Order.UpdateSellStatus(sniffData, sellStatus)

    return sniffData

  def SellOcoCancel(sniffData, response):

    orderListId, contingencyType, listOrderStatus, listClientOrderId, orderReports = Parse.OcoMain(response)

    stopStatus = ''; limitStatus = ''

    for report in orderReports:

      if report['type'] != 'STOP_LOSS_LIMIT':

        ordertype, orderId, clientOrderId, executedQty, status, price = Parse.OcoReport(report)

        sniffData = SniffOrderUpdate.OcoLimitReport(
                                                      sniffData,
                                                      ordertype,
                                                      orderId,
                                                      clientOrderId,
                                                      price,
                                                      executedQty,
                                                      status
                                                    )

        limitStatus = status

      else:

        ordertype, orderId, clientOrderId, executedQty, status, stopPrice, price = Parse.OcoReport(report)

        sniffData = SniffOrderUpdate.OcoStopLossReport(
                                                        sniffData,
                                                        ordertype,
                                                        orderId,
                                                        clientOrderId,
                                                        price,
                                                        stopPrice,
                                                        executedQty,
                                                        status
                                                      )

        stopStatus = status

    sellStatus = ocoSellOrderStatusDiscrimination(stopStatus, limitStatus)

    sniffData = Order.UpdateSellStatus(sniffData, sellStatus)

    return sniffData

def ocoSellOrderStatusDiscrimination(stopStatus, limitStatus):

  if stopStatus == limitStatus : return stopStatus

  elif stopStatus == 'FILLED' or limitStatus == 'FILLED' : return 'FILLED'

  elif stopStatus == 'EXPIRED' or limitStatus == 'EXPIRED' : return 'EXPIRED'

  elif stopStatus == 'CANCELED' or limitStatus == 'CANCELED' : return 'CANCELED'

  elif stopStatus == 'REJECTED' or limitStatus == 'REJECTED' : return 'REJECTED'

  elif stopStatus == 'PENDING_CANCEL' or limitStatus == 'PENDING_CANCEL' : return 'PENDING_CANCEL'

  else : return 'UNDEFINED'

