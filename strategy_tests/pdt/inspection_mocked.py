from time import sleep

from utilities.helpers import Stamp

from binance import Binance

from mockedorders import MockedOrder
from orderparams import SignalOrdersParams

from orderresponsehandlers import HandleSignalOrder
from strategy.orders.divergence_orders import ProcessResponse

from strategy.trade.trade_signal import Filters, SignalTrade

from controllers.signals.signal import Signal
from controllers.signals.arbitrage import SignalArbitrageRead
from controllers.signals.orders import SignalOrderUpdate, SignalOrderRead
from controllers.signals.trade import SignalTradeUpdate, SignalTradeRead

from config.pdt.strategy import TEST_STAGE, ORDER_STAGE


def testTradeParams(signal):

  testStage = SignalTradeRead.TestStage(signal.data)

  if TEST_STAGE[testStage] == 'BUY_PARAMS':

    testBuyParams(signal)

  elif TEST_STAGE[testStage] == 'SELL_PARAMS':

    testSellParams(signal)

  elif TEST_STAGE[testStage] == 'SWAP_PARAMS':

    testSwapParams(signal)

  elif TEST_STAGE[testStage] == 'COMPLETE':

    SignalTradeUpdate.Stage(signal.data)

def testBuyParams(signal):

  buyMarket, buyPrice = SignalArbitrageRead.Buy(signal.data)

  quantity, amount = SignalOrdersParams.FixedQuantity(buyMarket, buyPrice)

  buyQty = Filters.LotSizeVerification(signal.data, buyMarket, quantity)

  signal.data = SignalTradeUpdate.Quantity(signal.data, amount)

  signal.data = SignalOrderUpdate.BuyOrderQuantity(signal.data, f'{buyQty:.8f}')

  condition, filterPass = Filters.Validation(signal.data, buyMarket, buyQty, buyPrice)

  if filterPass:

    signal.data = SignalTradeUpdate.TestStage(signal.data)

    testTradeParams(signal)

  else:

    signal.data = SignalOrderUpdate.BuyErrorLog(signal.data, condition)

    SignalTrade.WrapUp(signal, 'halted')

def testSellParams(signal):

  sellMarket, sellPrice = SignalArbitrageRead.Sell(signal.data)

  quantity = SignalOrderRead.BuyOrderQuantity(signal.data)

  signal.data = SignalOrderUpdate.SellOrderQuantity(signal.data, f'{quantity:.8f}')

  condition, filterPass = Filters.Validation(signal.data, sellMarket, quantity, sellPrice)

  if filterPass:

    signal.data = SignalTradeUpdate.TestStage(signal.data)

    testTradeParams(signal)

  else:

    signal.data = SignalOrderUpdate.SellErrorLog(signal.data, condition)

    SignalTrade.WrapUp(signal, 'halted')

def testSwapParams(signal):

  sellPrice = SignalArbitrageRead.SellPrice(signal.data)

  sellQty = SignalOrderRead.SellOrderQuantity(signal.data)

  soldCmlQuoteQty = sellQty * sellPrice

  swapMarket, swapPrice, swapSide = SignalArbitrageRead.Swap(signal.data)

  swapQty = soldCmlQuoteQty / swapPrice if swapSide == 'BUY' else soldCmlQuoteQty

  swapQty = Filters.LotSizeVerification(signal.data, swapMarket, swapQty)

  signal.data = SignalOrderUpdate.SwapOrderQuantity(signal.data, f'{swapQty:.8f}')

  condition, filterPass = Filters.Validation(signal.data, swapMarket, swapQty, swapPrice)

  if filterPass:

    signal.data = SignalTradeUpdate.TestStage(signal.data)

    testTradeParams(signal)

  else:

    signal.data = SignalOrderUpdate.SwapErrorLog(signal.data, condition)

    SignalTrade.WrapUp(signal, 'halted')

def buyMarketInspection(signal):

  stage = SignalOrderRead.BuyOrderStage(signal.data)

  if ORDER_STAGE[stage] == 'NOT_SET':

    buyParams(signal)

  elif ORDER_STAGE[stage] == 'PARAMS_SET':

    buyOrder(signal)

  elif ORDER_STAGE[stage] == 'OPENED':

    buyOrderInspection(signal)

  elif ORDER_STAGE[stage] == 'FILLED':

    SignalTradeUpdate.Stage(signal.data)

  elif ORDER_STAGE[stage] == 'REJECTED/EXPIRED':

    HandleSignalOrder.OrderRejection(signal)

def buyParams(signal, filtersPass = True, condition = 'NaN'):

  signal.data = SignalOrderUpdate.BuyOrderStage(signal.data)

  Signal.SaveData(signal.data, signal.pair)

  buyMarketInspection(signal)

def buyOrder(signal):

  quantity = SignalOrderRead.BuyOrderQuantity(signal.data)

  buyMarket, price = SignalArbitrageRead.Buy(signal.data)

  status = 'NEW'

  fakeResponse, submitFlag = MockedOrder.Submit('LIMIT', buyMarket, 'BUY',
                                                f'{quantity:.8f}',
                                                f'{price:.8f}',
                                                status)

  if submitFlag: 

    signal.data = ProcessResponse.BuyOrder(signal.data, fakeResponse)

    signal.data = SignalOrderUpdate.BuyOrderExecutionTime(signal.data, Stamp.Create())

    Signal.SaveData(signal.data, signal.pair)

    buyMarketInspection(signal)

  else:

    signal.data = SignalOrderUpdate.BuyErrorLog(signal.data, fakeResponse)

    HandleSignalOrder.SubmitFailure(signal)

    sleep(30)

def buyOrderInspection(signal):

  clientId = SignalOrderRead.BuyOrderClientId(signal.data)

  quantity = SignalOrderRead.BuyOrderQuantity(signal.data)

  market, price = SignalArbitrageRead.Buy(signal.data)

  tickerResponse, submit = Binance.PriceTicker(market)
  currentPrice = float(tickerResponse['price']) if submit else 0

  print(market + ' BUY ORDER PRICE: ', price, ' CURRENT PRICE: ', currentPrice)

  status = 'FILLED' if (currentPrice <= price) else 'NEW'

  fakeResponse, sumbitFlag = MockedOrder.QueryBuy(market,
                                                  price,
                                                  clientId,
                                                  executedQty = f'{quantity:.8f}',
                                                  status = status)

  if sumbitFlag:

    signal.data = ProcessResponse.BuyQuery(signal.data, fakeResponse)

  else: 

    signal.data = SignalOrderUpdate.BuyErrorLog(signal.data, fakeResponse)

    HandleSignalOrder.SubmitFailure(signal)

  SignalOrderRead.BuyOrderStage(signal.data) == 2 and sleep(30)

def sellMarketInspection(signal):

  stage = SignalOrderRead.SellOrderStage(signal.data)

  if ORDER_STAGE[stage] == 'NOT_SET':

    sellParams(signal)

  elif ORDER_STAGE[stage] == 'PARAMS_SET':

    sellOrder(signal)

  elif ORDER_STAGE[stage] == 'OPENED':

    sellOrderInspection(signal)

  elif ORDER_STAGE[stage] == 'FILLED':

    SignalTradeUpdate.Stage(signal.data)

  elif ORDER_STAGE[stage] == 'REJECTED/EXPIRED':

    HandleSignalOrder.OrderRejection(signal)

def sellParams(signal):

  signal.data = SignalTradeUpdate.Stage(signal.data)

  sellMarket = SignalArbitrageRead.SellMarket(signal.data)

  boughtQuantity = SignalOrderRead.BuyOrderExecutedQty(signal.data)

  quantity = Filters.LotSizeVerification(signal.data, sellMarket, boughtQuantity)

  signal.data = SignalOrderUpdate.SellOrderQuantity(signal.data, f'{quantity:.8f}')

  signal.data = SignalOrderUpdate.SellOrderStage(signal.data)

  Signal.SaveData(signal.data, signal.pair)

  sellMarketInspection(signal)

def sellOrder(signal):

  quantity = SignalOrderRead.SellOrderQuantity(signal.data)

  sellMarket, price = SignalArbitrageRead.Sell(signal.data)

  status = 'NEW'

  fakeResponse, submitFlag = MockedOrder.Submit('LIMIT', sellMarket, 'SELL',
                                                f'{quantity:.8f}',
                                                f'{price:.8f}',
                                                status)

  if submitFlag: 

    signal.data = ProcessResponse.SellOrder(signal.data, fakeResponse)

    signal.data = SignalOrderUpdate.SellOrderExecutionTime(signal.data, Stamp.Create())

    Signal.SaveData(signal.data, signal.pair)

    sellMarketInspection(signal)

  else:

    signal.data = SignalOrderUpdate.SellErrorLog(signal.data, fakeResponse)

    HandleSignalOrder.SubmitFailure(signal)

    sleep(30)

def sellOrderInspection(signal):

  clientId = SignalOrderRead.SellOrderClientId(signal.data)

  quantity = SignalOrderRead.SellOrderQuantity(signal.data)

  market, price = SignalArbitrageRead.Sell(signal.data)

  response, submit = Binance.PriceTicker(market)
  currentPrice = float(response['price']) if submit else 0

  print(market + ' SELL ORDER PRICE: ', price, ' CURRENT PRICE: ', currentPrice)

  status = 'FILLED' if (currentPrice >= price) else 'NEW'

  fakeResponse, sumbitFlag = MockedOrder.QuerySell(market,
                                                   price,
                                                   clientId,
                                                   executedQty = f'{quantity:.8f}',
                                                   status = status)

  if sumbitFlag:

    signal.data = ProcessResponse.SellQuery(signal.data, fakeResponse)

  else: 

    signal.data = SignalOrderUpdate.SellErrorLog(signal.data, fakeResponse)

    HandleSignalOrder.SubmitFailure(signal)

  SignalOrderRead.SellOrderStage(signal.data) == 2 and sleep(30)


def swapMarketInspection(signal):

  stage = SignalOrderRead.SwapOrderStage(signal.data)

  if ORDER_STAGE[stage] == 'NOT_SET':

    swapParams(signal)

  elif ORDER_STAGE[stage] == 'PARAMS_SET':

    swapOrder(signal)

  elif ORDER_STAGE[stage] == 'OPENED':

    swapOrderInspection(signal)

  elif ORDER_STAGE[stage] == 'FILLED':

    swapOrderComplete(signal)

  elif ORDER_STAGE[stage] == 'REJECTED/EXPIRED':

    HandleSignalOrder.OrderRejection(signal)

def swapParams(signal):

  swapMarket = SignalArbitrageRead.SwapMarket(signal.data)

  swapQty = SignalOrderRead.SwapOrderQuantity(signal.data)

  quantity = Filters.LotSizeVerification(signal.data, swapMarket, swapQty)

  signal.data = SignalOrderUpdate.SwapOrderQuantity(signal.data, f'{quantity:.8f}')

  signal.data = SignalOrderUpdate.SwapOrderStage(signal.data)

  Signal.SaveSwapData(signal.data, signal.pair)

  swapMarketInspection(signal)

def swapOrder(signal):

  quantity = SignalOrderRead.SwapOrderQuantity(signal.data)

  swapMarket, price, side = SignalArbitrageRead.Swap(signal.data)

  status = 'NEW'

  fakeResponse, submitFlag = MockedOrder.Submit('LIMIT', swapMarket, side,
                                                f'{quantity:.8f}',
                                                f'{price:.8f}',
                                                status)

  if submitFlag: 

    signal.data = ProcessResponse.SwapOrder(signal.data, fakeResponse)

    signal.data = SignalOrderUpdate.SwapOrderExecutionTime(signal.data, Stamp.Create())

    Signal.SaveSwapData(signal.data, signal.pair)

    swapMarketInspection(signal)

  else:

    signal.data = SignalOrderUpdate.SwapErrorLog(signal.data, fakeResponse)

    HandleSignalOrder.SubmitFailure(signal)

def swapOrderInspection(signal):

  quantity = SignalOrderRead.SwapOrderQuantity(signal.data)

  clientId = SignalOrderRead.SwapOrderClientId(signal.data)

  market, price, side = SignalArbitrageRead.Swap(signal.data)

  response, submit = Binance.PriceTicker(market)

  currentPrice = float(response['price']) if submit else 0

  if side == 'BUY':

    print(market + ' BUY-SWAP ORDER TH PRICE: ', price, ' CURRENT PRICE: ', currentPrice)
    status = 'FILLED' if currentPrice <= price else 'NEW'

    price = min(price, currentPrice)

  else:

    print(market + ' SELL-SWAP ORDER TH PRICE: ', price, ' CURRENT PRICE: ', currentPrice)
    status = 'FILLED' if currentPrice >= price else 'NEW'

    price = max(price, currentPrice)

  fakeResponse, sumbitFlag = MockedOrder.Query(market, price, clientId,
                                               executedQty = f'{quantity:.8f}',
                                               status = status)

  if sumbitFlag:

    signal.data = ProcessResponse.SwapQuery(signal.data, fakeResponse)

    SignalOrderRead.SwapOrderStage(signal.data) == 2 and sleep(10)

    swapMarketInspection(signal)

  else: 

    signal.data = SignalOrderUpdate.SwapErrorLog(signal.data, fakeResponse)

    HandleSignalOrder.SubmitFailure(signal)

def swapOrderComplete(signal):

  print('DEBUG swap order complete')

  Signal.SaveSwapData(signal.data, signal.pair)


def mergeAndComplete(signal):

  swapData = Signal.LoadSwapFile(signal.pair)

  signal.data = SignalOrderUpdate.SwapData(signal.data, swapData)

  swapStage = SignalOrderRead.SwapOrderStage(signal.data)

  if ORDER_STAGE[swapStage] == 'FILLED':

    SignalTradeUpdate.Stage(signal.data)

    SignalTrade.WrapUp(signal, 'complete')
