from time import sleep
from orders import OrderId

from snifforderFunctions import SniffOrderRead

from helpers import Helper

class MockedOrder(object):

  def __init__(self):
    pass

  def Submit(ordertype, market, side, qty, price, status, stopPrice = 'NaN', icebergQty = 'NaN', errFlag = False, errMsg = 'NaN'):

    if not errFlag: 

      if status == 'FILLED': 

        executedQty = qty

        cmlQuoteQty = float(qty) * float(price)

      else:
        
        executedQty = '0.00000'

        cmlQuoteQty = 0.00

      fakeJson = {
                  'orderId' : Helper.RandomNumber(),
                  'clientOrderId' : OrderId.Generate(market, side, ordertype),
                  'price' : '0.00000000',
                  'executedQty' : executedQty,
                  'cummulativeQuoteQty' : f'{cmlQuoteQty:.8f}',
                  'status' : status,
                  'type' : ordertype,
                  'fills' : { 'price' : price }
                  }

      sleep(1)

      return fakeJson, True
      
    return errMsg, False

  def SubmitOco(market, side, qty, price, stopPrice, stopLimitPrice, 
                status = 'NEW', errFlag = False, errMsg = 'NaN'):

    if not errFlag:

      if stopLimitPrice == 'NaN' : stopLimitPrice = '0.00000'

      if status == 'NEW':
        
        executedQty = '0.00000'

        cmlQuoteQty = 0.00

      else:

        executedQty = qty

        cmlQuoteQty = float(qty) * float(price)

      listOrderId, limitOrderId, stopOrderId = OrderId.GenerateOcoList(market, side)

      fakeJson = {
                  'orderListId' : Helper.RandomNumber(),
                  'contingencyType' : 'OCO',
                  'listOrderStatus' : 'EXECUTING', 
                  'listClientOrderId' : listOrderId,
                  'orderReports' : [{
                      'type' : 'STOP_LOSS_LIMIT',
                      'orderId' : Helper.RandomNumber(),
                      'clientOrderId' : stopOrderId,
                      'executedQty' : executedQty,
                      'cummulativeQuoteQty' : f'{cmlQuoteQty:.8f}',
                      'status' : status,
                      'price' : stopLimitPrice,
                      'side' : side,
                      'stopPrice' : stopPrice, 
                  },{
                      'type' : 'LIMIT_MAKER',
                      'orderId' : Helper.RandomNumber(),
                      'clientOrderId' : limitOrderId,
                      'executedQty' : executedQty,
                      'cummulativeQuoteQty' : f'{cmlQuoteQty:.8f}',
                      'status' : status,
                      'price' : price,
                      'side' : side
                  }]
                }

      sleep(1)

      return fakeJson, True
      
    return errMsg, False

  def QueryBuy(market, price, Id, executedQty = 100, status = 'FILLED', errFlag = False, errMsg = 'NaN'):

    if not errFlag:

      if status != 'FILLED':
        
        executedQty = 0.00

        cmlQuoteQty = 0.00

      else:

        cmlQuoteQty = float(executedQty) * float(price)

      fakeJson = {
                  'executedQty': f'{executedQty:.8f}',
                  'cummulativeQuoteQty' : f'{cmlQuoteQty:.8f}',
                  'status' : status
                 }

      sleep(1)

      return fakeJson, True
  
    return errMsg, False

  def QuerySell(market, price, Id, sniffData = False, executedQty = 100, status = 'FILLED', errFlag = False, errMsg = 'NaN'):

    if not errFlag: 

      if status != 'FILLED':
        
        executedQty = 0.00

        cmlQuoteQty = 0.00

      else:

        cmlQuoteQty = float(executedQty) * float(price)

      fakeJson = {
                  'orderId': Id,
                  'clientOrderId': Id,
                  'executedQty': f'{executedQty:.8f}',
                  'cummulativeQuoteQty' : f'{cmlQuoteQty:.8f}',
                  'status': status,
                  'type': 'QUERY_SELL',
                 }

      sleep(1)

      return fakeJson, True

    else:
      
      return errMsg, False

  def QuerySellOco(Id, market, sniffData, status = 'ALL_DONE', errFlag = False, errMsg = 'NaN'):

    if not errFlag:

      if status != 'ALL_DONE':

        statusType = 'EXEC_STARTED'

        orderStatus = 'EXECUTING'
      
      else:
        
        statusType = 'ALL_DONE'

        orderStatus = 'ALL_DONE'

      listId, limitId, stopId = SniffOrderRead.SellOrderIds(sniffData)

      clientListId, clientLimitId, clientStopId = SniffOrderRead.SellOrderClientIds(sniffData)

      fakeJson = {
                  'orderListId': listId,
                  'contingencyType': 'OCO',
                  'listStatusType': statusType,
                  'listOrderStatus': orderStatus,
                  'listClientOrderId': clientListId,
                  'symbol': market,
                  'orders': [
                              {
                                'symbol': market,
                                'orderId': stopId,
                                'clientOrderId': clientStopId
                              },
                              {
                                'symbol': market,
                                'orderId': limitId,
                                'clientOrderId': clientLimitId
                              }
                            ]
                  }

      sleep(1)

      return fakeJson, True
      
    return errMsg, False

  def QuerySellOcoOrder(market, price, Id, sniffData, executedQty = 100, status = 'FILLED', errFlag = False, errMsg = 'NaN'):

    if not errFlag: 

      if status != 'FILLED':
        
        executedQty = 0.00
        cmlQuoteQty = 0.00

      else:

        cmlQuoteQty = float(executedQty) * float(price)

      if Id.split('_')[0] != 'ST':

        ordertype = 'LIMIT_MAKER'
        orderId = SniffOrderRead.SellOrderLimitId(sniffData)

      else:

        ordertype = 'STOP_LOSS_LIMIT'
        orderId = SniffOrderRead.SellOrderStopId(sniffData)

      fakeJson = {
                  'orderId': orderId,
                  'clientOrderId': Id,
                  'price': f'{price:.8f}',
                  'executedQty': f'{executedQty:.8f}',
                  'cummulativeQuoteQty' : f'{cmlQuoteQty:.8f}',
                  'status': status,
                  'type': ordertype
                 }

      sleep(1)

      return fakeJson, True

    else:
      
      return errMsg, False

  def Cancel(market, Id, status = 'CANCELED', errFlag = False, errMsg = 'NaN'):

    if not errFlag:

      fakeJson = {'symbol': market, 
                  'origClientOrderId': Id,
                  'clientOrderId' : OrderId.GenerateCancel(market),
                  'executedQty' : '0.00000',
                  'status' : status}
      
      sleep(1)

      return fakeJson, True

    return errMsg, False
  
  def CancelOco(market, Id, sniffData, status = 'CANCELED', side = 'SELL', errFlag = False, errMsg = 'NaN'):

    if not errFlag:

      listId, limitId, stopId = SniffOrderRead.SellOrderIds(sniffData)

      clientListId, clientLimitId, clientStopId = SniffOrderRead.SellOrderClientIds(sniffData)

      price, stopLoss, stopLimitPrice = SniffOrderRead.OcoSellOrderLimits(sniffData)

      fakeJson = {
                  'orderListId' : listId,
                  'contingencyType' : 'OCO',
                  'listOrderStatus' : 'ALL_DONE', 
                  'listClientOrderId' : clientListId,
                  'orderReports' : [{
                      'type' : 'STOP_LOSS_LIMIT',
                      'orderId' : stopId,
                      'clientOrderId' : clientStopId,
                      'executedQty' : '0.00000000',
                      'cummulativeQuoteQty' : '0.00000000',
                      'status' : status,
                      'price' : stopLimitPrice,
                      'side' : side,
                      'stopPrice' : stopLoss, 
                  },{
                      'type' : 'LIMIT_MAKER',
                      'orderId' : limitId,
                      'clientOrderId' : clientLimitId,
                      'executedQty' : '0.00000000',
                      'cummulativeQuoteQty' : '0.00000000',
                      'status' : status,
                      'price' : price,
                      'side' : side
                  }]
                }

      sleep(1)

      return fakeJson, True

    return errMsg, False
