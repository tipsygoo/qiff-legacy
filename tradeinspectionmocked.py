from utilities.helpers import Stamp
from utilities.formatting import FormatString

from indicatorsdigest import Digest

from prediction import Oracle
from klines import GetValue, Klines

from trade import Trade, TradeLabel

from orders import ProcessResponse
from mockedorders import MockedOrder
from orderresponsehandlers import Handle
from orderparams import BuyOrderParams, SellOrderParams, TrailingParams

from sniffFunctions import Sniff
from snifforderFunctions import SniffOrderUpdate, SniffOrderRead
from snifftradeFunctions import SniffTradeUpdate, SniffTradeRead

from config.strategy.cft import BUY_MODE, SELL_MODE
from config.strategy.cft import EXPIRE_BY_KLINES, KLINES_TH
from config.strategy.cft import TARGET_EXIT_MODE, STOP_LOSS_EXIT_MODE, DRAG_BACK_EXIT_MODE


def marketInspection(sniff, ns):

  currentStatus = SniffOrderRead.BuyOrderStatus(sniff.data)

  if currentStatus == 0:

    prognosticator(sniff)

  elif currentStatus == 1:  ## PREDICTED (1)

    setTradeParams(sniff, ns)

  elif currentStatus == 2:  ## PARAMS SET (2)

    buyOrder(sniff, ns)

  elif currentStatus == 3:  ## BUY ORDER OPENED (3)

    buyOrderInspection(sniff, ns)

  elif currentStatus == 4:  ## BUY ORDER FILLED (4)

    sellMarketInspection(sniff, ns)

  elif currentStatus == 5:  ## BUY ORDER REJECTED/EXPIRED (5)

    Handle.OrderRejection(sniff, ns)

def prognosticator(sniff):

  prediction = Oracle.PredictTrade(sniff.predictionData)

  if prediction == 'trade':

    sniff.data = SniffTradeUpdate.Status(sniff.data)

    sniff.data = SniffOrderUpdate.OrderStatus(sniff.data)

    if TARGET_EXIT_MODE == 'PREDICT_TRAIL':

      prediction = Oracle.PredictTrail(sniff.predictionData)

      tradeTargetExitMode = 'TRAIL' if prediction == 'trail' else 'IMMEDIATE'

    else:

      tradeTargetExitMode = TARGET_EXIT_MODE

    sniff.data = SniffTradeUpdate.TargetExitMode(sniff.data, tradeTargetExitMode)

def setTradeParams(sniff, ns, filtersPass = True, condition = 'NaN'):

  price, index  = Digest.LastPrice(ns.df, index = True)

  mockQuantity = 100

  sniff.data = SniffTradeUpdate.StartingIndex(sniff.data, index)

  sniff.data = SniffTradeUpdate.StartingPrice(sniff.data, price)

  sniff.data = SniffTradeUpdate.Quantity(sniff.data, mockQuantity)

  if filtersPass:

    sniff.data = SniffOrderUpdate.OrderStatus(sniff.data)

    marketInspection(sniff, ns)

  else: 

    sniff.data = SniffOrderUpdate.BuyErrorLog(sniff.data, condition)

    Handle.TradeParams(sniff, ns)

def buyOrder(sniff, ns):

  quantity = SniffTradeRead.Quantity(sniff.data)

  if BUY_MODE == 'MARKET':

    mockedMktPrice = Digest.LastPrice(ns.df)

    fakeResponse, submitFlag = MockedOrder.Submit(
                                                  'MARKET',
                                                  sniff.market,
                                                  'BUY',
                                                  f'{quantity:.8f}',
                                                  f'{mockedMktPrice:.8f}',
                                                  'NEW'
                                                  )
  elif BUY_MODE == 'LIMIT':

    startingPrice = SniffTradeRead.StartingPrice(sniff.data)

    fakeResponse, submitFlag = MockedOrder.Submit(
                                                  'LIMIT',
                                                  sniff.market,
                                                  'BUY',
                                                  f'{quantity:.8f}',
                                                  f'{startingPrice:.8f}',
                                                  'NEW'
                                                  )

  if submitFlag: 

    sniff.data = ProcessResponse.BuyOrder(sniff.data, fakeResponse)

    sniff.data = SniffOrderUpdate.SetBuyOrderExecutionTime(sniff.data, Stamp.Create())

    Sniff.SaveData(sniff.data, sniff.market)

    marketInspection(sniff, ns)

  else:

    sniff.data = SniffOrderUpdate.BuyErrorLog(sniff.data, fakeResponse)

    Handle.SubmitFailure(sniff, ns)

def buyOrderInspection(sniff, ns):

  clientId = SniffOrderRead.BuyOrderClientId(sniff.data)
  
  price = SniffTradeRead.StartingPrice(sniff.data)
  
  fakeResponse, sumbitFlag = MockedOrder.QueryBuy(sniff.market, price, clientId, status = 'FILLED')
      
  if sumbitFlag:
      
    sniff.data = ProcessResponse.BuyQuery(sniff.data, fakeResponse)

  else: 
      
    sniff.data = SniffOrderUpdate.BuyErrorLog(sniff.data, fakeResponse)
            
    Handle.SubmitFailure(sniff, ns)

def sellMarketInspection(sniff, ns): 

  sellOrderStatus = SniffOrderRead.SellOrderStatus(sniff.data)
  
  if sellOrderStatus == 0:

    setSellTarget(sniff, ns)

  elif sellOrderStatus == 1:  ##  TARGET SET (1)

    sellOrder(sniff, ns)

  elif sellOrderStatus == 2:  ##  OPENED FOR LIMIT_WAIT || PARAMS SET FOR WAIT_MARKET (2)

    sniffLogging(sniff, ns)
     
  elif sellOrderStatus == 3:  ##  FILLED (3)

    tradeCompleted(sniff, ns)

  elif sellOrderStatus == 4:  ##  REJECTED/EXPIRED (4)

    Handle.OrderRejection(sniff, ns)

  elif sellOrderStatus == 5 and SELL_MODE == 'LIMIT_WAIT':  ##  REQUEST SUBMITED CANCEL (5)

    sellOrderInspection(sniff, ns, 'CANCELED')

  elif sellOrderStatus == 5 and SELL_MODE != 'LIMIT_WAIT':  ##  REQUEST SUBMITED QUERY (5)

    sellOrderInspection(sniff, ns, 'FILLED')

  elif sellOrderStatus == 6:  ##  CANCEL CONFIRMED || RESET PARAMS NEEDED (6)

    logTradeInfo(sniff, ns) 

  elif sellOrderStatus == 7:  ##  TRADE INFO LOGGED (7)

    resetSellParams(sniff, ns)
  
  elif sellOrderStatus == 8:  ##  SELL PARAMS RESETED (8)

    nextSellOrder(sniff, ns)

  elif sellOrderStatus == 9:  ##  NEXT SELL ORDER OPENED AND NEED TO WAIT FOR COMPLITION (9)

    sellOrderWatcher(sniff, ns)

def setSellTarget(sniff, ns):

  targetPrice = SellOrderParams.RecursiveTargetCalculation(sniff.data, ns.df)

  sniff.data = SniffOrderUpdate.SellTarget(sniff.data, f'{targetPrice:.8f}')

  if SELL_MODE == 'LIMIT_WAIT':

    sniff.data = SniffOrderUpdate.OrderStatus(sniff.data)  ## TARGET SET (1)

  else:

    sniff.data = SniffOrderUpdate.OrderStatus(sniff.data, 2)  ## LOGGING (2) 

def sellOrder(sniff, ns):

  executedQty = SniffOrderRead.BuyOrderExecutedQty(sniff.data)

  verifiedQty = Trade.LotSizeVerification(sniff.data, executedQty)

  if SELL_MODE == 'WAIT_MARKET':

    mockedMktPrice = Digest.LastPrice(ns.df)

    fakeResponse, submitFlag = MockedOrder.Submit(
                                                  'MARKET',
                                                  sniff.market,
                                                  'SELL',
                                                  f'{verifiedQty:.8f}',
                                                  f'{mockedMktPrice:.8f}',
                                                  'NEW'
                                                  )

  elif SELL_MODE == 'WAIT_LIMIT':

    lastPrice = Digest.LastPrice(ns.df)

    targetPrice = SniffOrderRead.SellOrderTarget(sniff.data)

    target = max(lastPrice, targetPrice)

    fakeResponse, submitFlag = MockedOrder.Submit(
                                                  'LIMIT',
                                                  sniff.market,
                                                  'SELL',
                                                  f'{verifiedQty:.8f}',
                                                  f'{target:.8f}',
                                                  'NEW'
                                                  )

  if submitFlag:

    sniff.data = ProcessResponse.SellOrder(sniff.data, fakeResponse)

    sniff.data = SniffOrderUpdate.SetSellOrderExecutionTime(sniff.data, Stamp.Create())

    Sniff.SaveData(sniff.data, sniff.market)

  else:

    sniff.data = SniffOrderUpdate.SellErrorLog(sniff.data, fakeResponse)

    Handle.SubmitFailure(sniff, ns)

    sniff.data = SniffOrderUpdate.OrderStatus(sniff.data, -1)  ## BACK TO NOT SET (0)

def sniffLogging(sniff, ns):

  totalClosedKl, sniff.lastKl = Klines.TotalClosed(
                                                    sniff.market,
                                                    sniff.data,
                                                    sniff.lastKl,
                                                    ns.df
                                                  )

  target, stopLoss, dragBack = SniffTradeRead.Thresholds(sniff.data)

  price = Digest.LastPrice(ns.df)

  deltaPercent = FormatString.DeltaPercent((price/SniffOrderRead.BuyOrderPrice(sniff.data) - 1) * 100)

  print(sniff.sniffer_p.name + ' ' + str(sniff.sniffer_p.pid) + ' ' + '@sniffLogging' + ' ' + deltaPercent)

  if price >= target:

    tradeTargetExitMode = SniffTradeRead.TargetExitMode(sniff.data)

    if not SniffTradeRead.TargetReached(sniff.data):

      sniff.data = SniffTradeUpdate.SetTargetReached(sniff.data)

      Sniff.SaveData(sniff.data, sniff.market)

      if tradeTargetExitMode == 'IMMEDIATE':

        targetReached(sniff, ns)

    if tradeTargetExitMode == 'TRAIL':

      thresholdReached(sniff, ns)

  elif dragBack < price <= stopLoss:

    if not SniffTradeRead.StopLimitReached(sniff.data):

      sniff.data = SniffTradeUpdate.SetStopLimitReached(sniff.data)

      Sniff.SaveData(sniff.data, sniff.market)

    if STOP_LOSS_EXIT_MODE == 'WHEN_EXPIRE' and EXPIRE_BY_KLINES and not totalClosedKl < KLINES_TH:

      thresholdReached(sniff, ns)

  elif price <= dragBack:

    if not SniffTradeRead.DragBackReached(sniff.data):

      sniff.data = SniffTradeUpdate.SetDragBackReached(sniff.data)

      sniff.data = SniffTradeUpdate.DragBackValue(sniff.data, price)

      Sniff.SaveData(sniff.data, sniff.market)

      if DRAG_BACK_EXIT_MODE == 'LIQUIDATE' or DRAG_BACK_EXIT_MODE == 'HOLD_IMMEDIATELY' or DRAG_BACK_EXIT_MODE == 'MITIGATE_IMMEDIATELY':

        thresholdReached(sniff, ns)

    elif SniffTradeRead.DragBackReached(sniff.data) and price < SniffTradeRead.DragBackValue(sniff.data):

      sniff.data = SniffTradeUpdate.DragBackValue(sniff.data, price)

      Sniff.SaveData(sniff.data, sniff.market)

    if EXPIRE_BY_KLINES and not totalClosedKl < KLINES_TH:

      if DRAG_BACK_EXIT_MODE == 'HOLD_WHEN_EXPIRE' or DRAG_BACK_EXIT_MODE == 'MITIGATE_WHEN_EXPIRE':

        thresholdReached(sniff, ns)

def targetReached(sniff, ns):

  if SELL_MODE == 'LIMIT_WAIT':

    sellOrderInspection(sniff, ns, 'FILLED')

    Sniff.SaveData(sniff.data, sniff.market)

  else:

    sellOrder(sniff, ns)

def thresholdReached(sniff, ns):
  
  if SELL_MODE == 'LIMIT_WAIT':

    cancelCurrentSellOrder(sniff, ns)

  else:

    sniff.data = SniffOrderUpdate.OrderStatus(sniff.data, 4)

    Sniff.SaveData(sniff.data, sniff.market)

def sellOrderInspection(sniff, ns, forcedStatus):
    
  clientId = SniffOrderRead.SellOrderClientListId(sniff.data)
  
  price = Digest.LastPrice(ns.df)

  fakeResponse, submitFlag = MockedOrder.QuerySell(sniff.market, price, clientId, status = forcedStatus)

  if submitFlag:

    sniff.data = ProcessResponse.SellQuery(sniff.data, fakeResponse)

  else:

    sniff.data = SniffOrderUpdate.SellErrorLog(sniff.data, fakeResponse)

    Handle.SubmitFailure(sniff, ns)

def sellOcoOrderInspection(sniff, ns, leg, forcedStatus):

  clientId = SniffOrderRead.SellOrderClientListId(sniff.data)

  fakeResponse, submitFlag = MockedOrder.QuerySellOco(clientId, sniff.market, sniff.data, status = forcedStatus)

  if submitFlag:

    status, clientOrdersIds = ProcessResponse.SellOcoQuery(fakeResponse)
    
    if status == 'ALL_DONE':
        
      fakeResponses = []
      
      submitFlags = []
      
      for clientId in clientOrdersIds:
          
        price = Digest.LastPrice(ns.df)

        if (leg == 'STOP_LOSS_LIMIT' and clientId.split('_')[0] == 'ST') or (leg == 'LIMIT_MAKER' and clientId.split('_')[0] == 'LM'):

            fakeResponse, submitFlag = MockedOrder.QuerySellOcoOrder(sniff.market, price, clientId, sniff.data, status = 'FILLED')

        else:

            fakeResponse, submitFlag = MockedOrder.QuerySellOcoOrder(sniff.market, price, clientId, sniff.data, status = 'EXPIRED')

        fakeResponses.append(fakeResponse)

        submitFlags.append(submitFlag)
          
      if all(submitFlags):
          
        sniff.data = ProcessResponse.SellOcoQueryOrders(sniff.data, fakeResponses)
          
      else:

        ocoResponse = ''

        for c, response in enumerate(fakeResponses):

          ocoResponse += response + ',' if c < len(fakeResponse) - 1 else response

        sniff.data = SniffOrderUpdate.SellErrorLog(sniff.data, ocoResponse)

        Handle.SubmitFailure(sniff, ns)

  else:

    sniff.data = SniffOrderUpdate.SellErrorLog(sniff.data, fakeResponse)

    Handle.SubmitFailure(sniff, ns)

def cancelCurrentSellOrder(sniff, ns):

  orderType = SniffOrderRead.SellOrderType(sniff.data)

  clientId = SniffOrderRead.SellOrderClientListId(sniff.data)

  if orderType == 'OCO':

    fakeResponse, submitFlag = MockedOrder.CancelOco(sniff.market, clientId, sniff.data, status = 'CANCELED')

  else:

    fakeResponse, submitFlag = MockedOrder.Cancel(sniff.market, clientId, status = 'CANCELED')

  if submitFlag:

    if orderType == 'OCO':

      sniff.data = ProcessResponse.SellOcoCancel(sniff.data, fakeResponse)

    else:

      sniff.data = ProcessResponse.SellCancel(sniff.data, fakeResponse)

    Sniff.SaveData(sniff.data, sniff.market)
    
    sellMarketInspection(sniff, ns)

  else:

    sniff.data = SniffOrderUpdate.SellErrorLog(sniff.data, fakeResponse)

    Handle.SubmitFailure(sniff, ns)

def logTradeInfo(sniff, ns):

    maxVal, minVal = GetValue.MaxMin(ns.rt_df)

    sniff.data = SniffTradeUpdate.MaxMin(sniff.data, maxVal, minVal)

    sniff.data = TradeLabel.Set(sniff.data)

    sniff.data = SniffOrderUpdate.OrderStatus(sniff.data)  ## TO TRADE INFO LOGGED (7)

    sellMarketInspection(sniff, ns)

def resetSellParams(sniff, ns):

  clientId = SniffOrderRead.SellOrderClientListId(sniff.data)

  if clientId != 'NaN':

    sniff.data = SniffOrderUpdate.AddSellOrderRegister(sniff.data)

  tradeLabel = SniffTradeRead.Label(sniff.data)

  if tradeLabel == 'Target' or tradeLabel == 'Stop Limit to Target' or tradeLabel == 'Drag Back to Target':

    trailingReset(sniff, ns)

  elif tradeLabel == 'Flat':

    flatReset(sniff, ns)

  elif tradeLabel == 'Stop Limit':

    stopLimitReset(sniff, ns)

  elif tradeLabel == 'Drag Back':

    dragBackReset(sniff, ns)

def trailingReset(sniff, ns):

  sniff.data = SniffOrderUpdate.SetSellOrderTrailing(sniff.data)

  currentPrice = Digest.LastPrice(ns.df)

  sellOrderRegistries = SniffOrderRead.SellOrderRegistries(sniff.data)

  if sellOrderRegistries == 1:

    target = SniffOrderRead.SellOrderTarget(sniff.data)

    basePrice = SniffOrderRead.BuyOrderPrice(sniff.data)

  else:

    target = SniffOrderRead.PreviousSellOrderTarget(sniff.data)

    basePrice = SniffOrderRead.PreviousSellOrderPreviousTarget(sniff.data)

  target = currentPrice if currentPrice > target else target

  newTarget, price, stopLimit = TrailingParams.Compute(sniff.data, target, basePrice, sellOrderRegistries)

  if currentPrice > stopLimit:

    sniff.data = SniffOrderUpdate.SellOrderType(sniff.data, 'OCO')

    sniff.data = SniffOrderUpdate.SellTarget(sniff.data, f'{newTarget:.8f}')

    sniff.data = SniffOrderUpdate.SellOrderPreviousTarget(sniff.data, f'{target:.8f}')

    sniff.data = SniffOrderUpdate.SellOrderLimits(
                                                   sniff.data,
                                                   f'{price:.8f}',
                                                   f'{stopLimit:.8f}',
                                                   f'{stopLimit:.8f}'
                                                 )

    sniff.data = SniffOrderUpdate.OrderStatus(sniff.data)  ## PARAMS RESET (8)

    sellMarketInspection(sniff, ns)

  else:

    flatReset(sniff, ns)

def flatReset(sniff, ns):

  target, stopLoss, dragBack = SniffTradeRead.Thresholds(sniff.data)

  MaxVal, MinVal = SniffTradeRead.PriceMaxMin(sniff.data)
  
  boughtPrice = SniffOrderRead.BuyOrderPrice(sniff.data)

  currentPrice = Digest.LastPrice(ns.df)

  stopLossLimit, stopLoss = SniffTradeRead.StopLimit(sniff.data)

  noProfitPrice = SellOrderParams.RecursiveTargetCalculation(sniff.data, ns.df, profit = False)

  minSelectedPrice = min(MaxVal, noProfitPrice)
  
  if currentPrice > boughtPrice:
      
    sniff.data = SniffOrderUpdate.SellOrderType(sniff.data, 'OCO')

    sniff.data = SniffOrderUpdate.SellTarget(sniff.data, f'{target:.8f}')

    sniff.data = SniffOrderUpdate.SellOrderLimits(
                                                  sniff.data,
                                                  f'{target:.8f}',
                                                  f'{boughtPrice:.8f}',
                                                  f'{boughtPrice:.8f}'
                                                 )

    sniff.data = SniffOrderUpdate.OrderStatus(sniff.data)  ## PARAMS RESET (8)

    sellMarketInspection(sniff, ns)

  elif minSelectedPrice > currentPrice > stopLoss:

    sniff.data = SniffOrderUpdate.SellOrderType(sniff.data, 'OCO')

    sniff.data = SniffOrderUpdate.SellTarget(sniff.data, f'{minSelectedPrice:.8f}')

    sniff.data = SniffOrderUpdate.SellOrderLimits(
                                                  sniff.data,
                                                  f'{minSelectedPrice:.8f}',
                                                  f'{stopLoss:.8f}',
                                                  f'{stopLossLimit:.8f}'
                                                 )

    sniff.data = SniffOrderUpdate.OrderStatus(sniff.data)  ## PARAMS RESET (8)

    sellMarketInspection(sniff, ns)

def stopLimitReset(sniff, ns):

  stopLossLimit, stopLoss = SniffTradeRead.StopLimit(sniff.data)

  sellTarget = SniffTradeRead.TargetValue(sniff.data)

  dragBackTh = SniffTradeRead.DragBackThreshold(sniff.data)

  boughtPrice = SniffOrderRead.BuyOrderPrice(sniff.data)

  currentPrice = Digest.LastPrice(ns.df)

  if currentPrice > stopLoss:

    flatReset(sniff, ns)

  else:

    if stopLoss > currentPrice > stopLossLimit:

      target = boughtPrice if not SniffTradeRead.DragBackReached(sniff.data) else sellTarget

      sniff.data = SniffOrderUpdate.SellOrderType(sniff.data, 'OCO')

      sniff.data = SniffOrderUpdate.SellTarget(sniff.data, f'{target:.8f}')

      sniff.data = SniffOrderUpdate.SellOrderLimits(
                                                    sniff.data,
                                                    f'{target:.8f}',
                                                    f'{stopLossLimit:.8f}', 
                                                    f'{stopLossLimit:.8f}'
                                                    )

      sniff.data = SniffOrderUpdate.OrderStatus(sniff.data)  ## PARAMS RESET (8)

      sellMarketInspection(sniff, ns)

    elif stopLossLimit > currentPrice > dragBackTh:

      target = stopLoss if not SniffTradeRead.DragBackReached(sniff.data) else boughtPrice

      sniff.data = SniffOrderUpdate.SellOrderType(sniff.data, 'OCO')

      sniff.data = SniffOrderUpdate.SellTarget(sniff.data, f'{target:.8f}')

      sniff.data = SniffOrderUpdate.SellOrderLimits(
                                                    sniff.data,
                                                    f'{target:.8f}',
                                                    f'{dragBackTh:.8f}',
                                                    f'{dragBackTh:.8f}'
                                                   )

      sniff.data = SniffOrderUpdate.OrderStatus(sniff.data)  ## PARAMS RESET (8)

      sellMarketInspection(sniff, ns)

def dragBackReset(sniff, ns):

  dragBackTh = SniffTradeRead.DragBackThreshold(sniff.data)

  currentPrice = Digest.LastPrice(ns.df)

  if currentPrice > dragBackTh:

    if DRAG_BACK_EXIT_MODE == 'LIQUIDATE' : stopLimitReset(sniff, ns)

  else:

    if DRAG_BACK_EXIT_MODE == 'LIQUIDATE':

      sniff.data = SniffOrderUpdate.SellOrderType(sniff.data, 'MARKET')

      sniff.data = SniffOrderUpdate.SellTarget(sniff.data, f'{currentPrice:.8f}')

    elif DRAG_BACK_EXIT_MODE == 'HOLD_IMMEDIATELY' or DRAG_BACK_EXIT_MODE == 'HOLD_WHEN_EXPIRE':

      sniff.data = SniffOrderUpdate.SellOrderType(sniff.data, 'LIMIT')

    elif DRAG_BACK_EXIT_MODE == 'MITIGATE_IMMEDIATELY' or DRAG_BACK_EXIT_MODE == 'MITIGATE_WHEN_EXPIRE':

      dragBackVal = SniffTradeRead.DragBackValue(sniff.data)

      MaxVal, MinVal = SniffTradeRead.PriceMaxMin(sniff.data)

      stopLossLimit, stopLoss = SniffTradeRead.StopLimit(sniff.data)

      if dragBackVal != -1 and dragBackTh >= currentPrice > dragBackVal:

        sniff.data = SniffOrderUpdate.SellOrderType(sniff.data, 'OCO')

        sniff.data = SniffOrderUpdate.SellTarget(sniff.data, f'{stopLoss:.8f}')

        sniff.data = SniffOrderUpdate.SellOrderLimits(
                                                      sniff.data,
                                                      f'{stopLoss:.8f}',
                                                      f'{dragBackVal:.8f}', 
                                                      f'{dragBackVal:.8f}'
                                                     )

      elif dragBackVal != -1 and dragBackTh >= currentPrice > MinVal:

        sniff.data = SniffOrderUpdate.SellOrderType(sniff.data, 'OCO')

        sniff.data = SniffOrderUpdate.SellTarget(sniff.data, f'{stopLoss:.8f}')

        sniff.data = SniffOrderUpdate.SellOrderLimits(
                                                      sniff.data,
                                                      f'{stopLoss:.8f}',
                                                      f'{MinVal:.8f}', 
                                                      f'{MinVal:.8f}'
                                                      )

      else:

        sniff.data = SniffOrderUpdate.SellOrderType(sniff.data, 'MARKET')

        sniff.data = SniffOrderUpdate.SellTarget(sniff.data, f'{currentPrice:.8f}')

    sniff.data = SniffOrderUpdate.OrderStatus(sniff.data)  ## PARAMS RESET (8)

    sellMarketInspection(sniff, ns)

def nextSellOrder(sniff, ns):

  orderType = SniffOrderRead.SellOrderType(sniff.data)

  executedQty = SniffOrderRead.BuyOrderExecutedQty(sniff.data)

  verifiedQty = Trade.LotSizeVerification(sniff.data, executedQty)

  if orderType == 'MARKET':

    mockedMktPrice = Digest.LastPrice(ns.df)

    fakeResponse, submitFlag = MockedOrder.Submit(
                                                  'MARKET',
                                                  sniff.market,
                                                  'SELL',
                                                  f'{verifiedQty:.8f}',
                                                  f'{mockedMktPrice:.8f}',
                                                  'NEW'
                                                  )

  elif orderType == 'LIMIT':

    target = SniffOrderRead.SellOrderTarget(sniff.data)

    fakeResponse, submitFlag = MockedOrder.Submit(
                                                  'LIMIT',
                                                  sniff.market,
                                                  'SELL',
                                                  f'{verifiedQty:.8f}',
                                                  f'{target:.8f}',
                                                  'NEW'
                                                  )
    
  elif orderType == 'STOP_LOSS_LIMIT':

    target = SniffOrderRead.SellOrderTarget(sniff.data)

    stopLoss = SniffOrderRead.SellOrderStopLoss(sniff.data)

    fakeResponse, submitFlag = MockedOrder.Submit(
                                                  'STOP_LOSS_LIMIT',
                                                  sniff.market,
                                                  'SELL',
                                                  f'{verifiedQty:.8f}',
                                                  f'{target:.8f}',
                                                  'NEW',
                                                  stopPrice = f'{stopLoss:.8f}'
                                                  )

  elif orderType == 'OCO':
      
    price, stopLoss, stopLimit = SniffOrderRead.OcoSellOrderLimits(sniff.data)

    fakeResponse, submitFlag = MockedOrder.SubmitOco(
                                                      sniff.market,
                                                      'SELL',
                                                      f'{verifiedQty:.8f}',
                                                      f'{price:.8f}', 
                                                      f'{stopLoss:.8f}',
                                                      f'{stopLimit:.8f}',
                                                      'NEW'
                                                    )

  if submitFlag:

    if orderType == 'OCO':
        
      sniff.data = ProcessResponse.SellOcoOrder(sniff.data, fakeResponse)
        
    else:
        
      sniff.data = ProcessResponse.SellOrder(sniff.data, fakeResponse)

    sniff.data = SniffOrderUpdate.SetSellOrderExecutionTime(sniff.data, Stamp.Create())

    Sniff.SaveData(sniff.data, sniff.market)
    
    sellMarketInspection(sniff, ns)
      
  else:

    sniff.data = SniffOrderUpdate.SellErrorLog(sniff.data, fakeResponse)

    Handle.SubmitFailure(sniff, ns)

    sniff.data = SniffOrderUpdate.OrderStatus(sniff.data, -6)  ## TO SNIFF LOGGING (2)
  
def sellOrderWatcher(sniff, ns):

  sellOrderType = SniffOrderRead.SellOrderType(sniff.data)

  price = SniffOrderRead.SellOrderPrice(sniff.data)

  sellTarget = SniffOrderRead.SellOrderTarget(sniff.data)

  limitPrice = SniffOrderRead.SellOrderLimitLossPrice(sniff.data)

  currentPrice = Digest.LastPrice(ns.df)

  deltaPercent = FormatString.DeltaPercent((currentPrice/SniffOrderRead.BuyOrderPrice(sniff.data) - 1) * 100)

  if sellOrderType == 'OCO':

    if not SniffOrderRead.SellOrderTrailing(sniff.data):

      print(sniff.sniffer_p.name + ' ' + str(sniff.sniffer_p.pid) + ' ' + '@sellOrderWatcher OCO StopLoss' + ' ' + deltaPercent)

      if currentPrice >= sellTarget:

        sellOcoOrderInspection(sniff, ns, 'LIMIT_MAKER', 'ALL_DONE')

        Sniff.SaveData(sniff.data, sniff.market)

      elif currentPrice <= limitPrice:

        sellOcoOrderInspection(sniff, ns, 'STOP_LOSS_LIMIT', 'ALL_DONE')

        Sniff.SaveData(sniff.data, sniff.market)

    else:

      print(sniff.sniffer_p.name + ' ' + str(sniff.sniffer_p.pid) + ' ' + '@sellOrderWatcher OCO Trailing' + ' ' + deltaPercent)

      if sellTarget <= currentPrice < price:

        cancelCurrentSellOrder(sniff, ns)

      elif currentPrice >= price:

        sellOcoOrderInspection(sniff, ns, 'LIMIT_MAKER', 'ALL_DONE')

        Sniff.SaveData(sniff.data, sniff.market)

      elif currentPrice <= limitPrice:

        sellOcoOrderInspection(sniff, ns, 'STOP_LOSS_LIMIT', 'ALL_DONE')

        Sniff.SaveData(sniff.data, sniff.market)

  else:

    print(sniff.sniffer_p.name + ' ' + str(sniff.sniffer_p.pid) + ' ' + '@sellOrderWatcher Limit' + ' ' + deltaPercent)

    if currentPrice >= sellTarget:

      sellOrderInspection(sniff, ns, 'FILLED')

      Sniff.SaveData(sniff.data, sniff.market)

def tradeCompleted(sniff, ns):

    profitReference = Trade.ComputeProfitReference(sniff.data)

    sellPrice = Trade.GetSellPrice(sniff.data)

    category = 'target' if sellPrice > profitReference else 'stoploss'

    Trade.WrapUp(sniff, ns, category)

