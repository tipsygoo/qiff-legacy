from time import sleep
from orders import OrderId

from snifforderFunctions import SniffOrderRead

from utilities.helpers import Helper

class MockedOrder():

  def Submit(ordertype, market, side, executedQty, price, status, stopPrice = 'NaN', icebergQty = 'NaN', errFlag = False, errMsg = 'NaN'):

    if not errFlag: 

      if status != 'FILLED':

        executedQty = '0.00000000'
        cmlQuoteQty = '0.00000000'

      else:

        cmlQuoteQty = '{:.8f}'.format(float(executedQty) * float(price))

      fakeJson = {
                  'orderId' : Helper.RandomNumber(),
                  'clientOrderId' : OrderId.Generate(market, side, ordertype),
                  'price' : '0.00000000',
                  'executedQty' : executedQty,
                  'cummulativeQuoteQty' : cmlQuoteQty,
                  'status' : status,
                  'type' : ordertype,
                  'fills' : { 'price' : price }
                  }

      sleep(1)

      return fakeJson, True

    return errMsg, False

  def SubmitOco(market, side, executedQty, price, stopPrice, stopLimitPrice, 
                status = 'NEW', errFlag = False, errMsg = 'NaN'):

    if not errFlag:

      if stopLimitPrice == 'NaN' : stopLimitPrice = '0.00000000'

      if status == 'NEW':

        executedQty = '0.00000000'
        cmlQuoteQty = '0.00000000'

      else:

        cmlQuoteQty = '{:.8f}'.format(float(executedQty) * float(price))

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
                      'cummulativeQuoteQty' : cmlQuoteQty,
                      'status' : status,
                      'price' : stopLimitPrice,
                      'side' : side,
                      'stopPrice' : stopPrice, 
                  },{
                      'type' : 'LIMIT_MAKER',
                      'orderId' : Helper.RandomNumber(),
                      'clientOrderId' : limitOrderId,
                      'executedQty' : executedQty,
                      'cummulativeQuoteQty' : cmlQuoteQty,
                      'status' : status,
                      'price' : price,
                      'side' : side
                  }]
                }

      sleep(1)

      return fakeJson, True

    return errMsg, False

  def QueryBuy(market, price, Id, executedQty = '{:.8f}'.format(100), status = 'FILLED', errFlag = False, errMsg = 'NaN'):

    if not errFlag:

      if status != 'FILLED':

        executedQty = '0.00000000'
        cmlQuoteQty = '0.00000000'

      else:

        cmlQuoteQty = '{:.8f}'.format(float(executedQty) * float(price))

      fakeJson = {
                  'orderId': Id,
                  'clientOderId': Id,
                  'executedQty': executedQty,
                  'cummulativeQuoteQty' : cmlQuoteQty,
                  'status' : status
                 }

      sleep(1)

      return fakeJson, True

    return errMsg, False

  def QuerySell(market, price, Id, executedQty = '{:.8f}'.format(100), status = 'FILLED', errFlag = False, errMsg = 'NaN'):

    if not errFlag: 

      if status != 'FILLED':

        executedQty = '0.00000000'
        cmlQuoteQty = '0.00000000'

      else:

        cmlQuoteQty = '{:.8f}'.format(float(executedQty) * float(price))

      fakeJson = {
                  'orderId': Id,
                  'clientOrderId': Id,
                  'executedQty': executedQty,
                  'cummulativeQuoteQty' : cmlQuoteQty,
                  'status': status,
                  'type': 'QUERY_SELL',
                 }

      sleep(1)

      return fakeJson, True

    else:

      return errMsg, False

  def Query(market, price, Id, executedQty = '{:.8f}'.format(100), status = 'FILLED', errFlag = False, errMsg = 'NaN'):

    if not errFlag: 

      if status != 'FILLED':

        executedQty = '0.00000000'
        cmlQuoteQty = '0.00000000'

      else:

        cmlQuoteQty = '{:.8f}'.format(float(executedQty) * float(price))

      fakeJson = {
                  'orderId': Id,
                  'clientOrderId': Id,
                  'executedQty': executedQty,
                  'cummulativeQuoteQty' : cmlQuoteQty,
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

  def QuerySellOcoOrder(market, price, Id, sniffData, executedQty = '{:.8f}'.format(100), status = 'FILLED', errFlag = False, errMsg = 'NaN'):

    if not errFlag: 

      if status != 'FILLED':

        executedQty = '0.00000000'
        cmlQuoteQty = '0.00000000'

      else:

        cmlQuoteQty = '{:.8f}'.format(float(executedQty) * float(price))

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
                  'executedQty': executedQty,
                  'cummulativeQuoteQty' : cmlQuoteQty,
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
                  'executedQty' : '0.00000000',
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
