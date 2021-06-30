import json
import pandas as pd
import hmac, hashlib
import urllib3, certifi

from text import Text
from notify import Notify
from orders import OrderId
from helpers import Stamp, Helper
from credentials import Key, Secret

from connections import binanceAPI, readTimeOut, connectTimeOut


class Binance(object):
  
  def __init__(self):
    pass

  def SignRequest(url, payload):

    payloadB = payload.encode('utf-8')

    signature = hmac.new(Secret, payloadB, hashlib.sha256).hexdigest()
    
    completeURL = url + '?' + payload + '&signature=' + signature
    
    header = { 'X-MBX-APIKEY': Key }
  
    return completeURL, header

  def SubmitRequest(url, header, method):
    
    timeout = urllib3.Timeout(connect = connectTimeOut, read = readTimeOut)

    http = urllib3.PoolManager(cert_reqs = 'CERT_REQUIRED', ca_certs = certifi.where())
        
    try:

      # if header:

      head = header if header else {}

      requestResponse = http.request(method, url, headers = head, timeout = timeout)
      
      # else:
        
      #   requestResponse = http.request(method, url, timeout = timeout)
  
      if requestResponse.status == 200:
        
        jsonRequestResponse = json.loads(requestResponse.data.decode('utf-8'))

        return jsonRequestResponse, True

      else:

        jsonRequestResponse = json.loads(requestResponse.data.decode('utf-8'))

        binanceApiMSG = str(jsonRequestResponse['msg'])
        
        return binanceApiMSG, False

    except Exception as e:  

      # print(Text.RED + 'error: Problem found [@Binance.SubmitRequest]' + Text.END)
      # print(Text.RED + str(e) + Text.END)

      return 'HTTP Exception @Binance.SubmitRequest, {}'.format(e), False

  def GetTickers24():

    url = binanceAPI + '/ticker/24hr'
    method = 'GET'
    header = False

    return Binance.SubmitRequest(url, header, method)

  def ExchangeInfo():

    url = binanceAPI + '/exchangeInfo'
    method = 'GET'
    header = False

    return Binance.SubmitRequest(url, header, method)

  def GetKlines(market, interval, limit = False):

    if not limit:

      url = binanceAPI + '/klines?symbol=' + market + '&interval=' + interval

    else:

      url = binanceAPI + '/klines?symbol=' + market + '&interval=' + interval + '&limit=' + str(limit)

    header = False
    method = 'GET'
    
    return Binance.SubmitRequest(url, header, method)

  def PriceTicker(market):
  
    url = binanceAPI + '/ticker/price?symbol=' + market
    method = 'GET'
    header = False

    return Binance.SubmitRequest(url, header, method)

class Account(object):

  def __init__(self):
    pass

  def Balance():

    url = binanceAPI + '/account'
    method = 'GET'
    payload = "timestamp=" + str(Stamp.Create())    

    completeURL, header = Binance.SignRequest(url, payload)

    return Binance.SubmitRequest(completeURL, header, method)

  def OpenOrders():

    url = binanceAPI + '/openOrders'
    method = 'GET'
    payload = "timestamp=" + str(Stamp.Create())    

    completeURL, header = Binance.SignRequest(url, payload)

    return Binance.SubmitRequest(completeURL, header, method)

class Market(object):

  def __init__(self):
    pass

  def FreeBalance(market, assetType = 'quote'):

    if assetType == 'quote' : asset = Helper.GetQuoteAsset(market)
    
    elif assetType == 'base' : asset = Helper.GetBaseAsset(market)
    
    if asset:

      response, connFlag = Account.Balance()

      if connFlag:

        df = pd.DataFrame(response['balances'])

        assetIndex = df[df['asset'] == asset].index[0]
        
        marketFreeBalance = df.iloc[assetIndex]['free']
        
        return marketFreeBalance
      
      else: 
        
        print('log: ' + str(response))

        return False
  
    else: 
        
      print('log: Asset not found [@Market.FreeBalance]')

      return False

class BinanceOrder(object):

  def __init__(self):
    pass

  def Market(market, side, quantity):
    
    url = binanceAPI + '/order'

    tipo = 'MARKET'
    
    method = 'POST'

    clientOrderId = OrderId.Generate(market, side, tipo)

    payload = 'symbol=' + market + '&side=' + side + '&type=' + tipo + \
              '&quantity=' + quantity + '&newClientOrderId=' + clientOrderId + \
              '&timestamp=' + str(Stamp.Create())
    
    completeURL, header = Binance.SignRequest(url, payload)
    
    return Binance.SubmitRequest(completeURL, header, method)

  def Limit(market, side, quantity, price, timeIF = 'GTC'):
    
    url = binanceAPI + '/order'

    tipo = 'LIMIT'

    method = 'POST'

    clientOrderId = OrderId.Generate(market, side, tipo)

    payload = 'symbol=' + market + '&side=' + side + '&type=' + tipo + '&timeInForce=' + timeIF + \
              '&quantity=' + quantity + '&price=' + price + '&newClientOrderId=' + clientOrderId + \
              '&timestamp=' + str(Stamp.Create())
               
    completeURL, header = Binance.SignRequest(url, payload)
    
    return Binance.SubmitRequest(completeURL, header, method)

  def LimitIceberg(market, side, quantity, price, ibQty, timeIF = 'GTC'):
    
    url = binanceAPI + '/order'

    tipo = 'LIMIT'

    method = 'POST'

    clientOrderId = OrderId.Generate(market, side, tipo)

    payload = 'symbol=' + market + '&side=' + side + '&type=' + tipo + '&timeInForce=' + timeIF + \
              '&quantity=' + quantity + '&price=' + price + '&newClientOrderId=' + clientOrderId + \
              '&icebergQty=' + ibQty + '&timestamp=' + str(Stamp.Create())
               
    completeURL, header = Binance.SignRequest(url, payload)
    
    return Binance.SubmitRequest(completeURL, header, method)

  def StopLimit(market, side, quantity, price, stopPrice, timeIF = 'GTC', respType = 'RESULT'):
    
    url = binanceAPI + '/order'

    tipo = 'STOP_LOSS_LIMIT'

    method = 'POST'

    clientOrderId = OrderId.Generate(market, side, 'STOPLIMIT')

    payload = 'symbol=' + market + '&side=' + side + '&type=' + tipo + '&timeInForce=' + timeIF + \
              '&quantity=' + quantity + '&price=' + price + '&newClientOrderId=' + clientOrderId + \
              '&stopPrice=' + stopPrice + '&newOrderRespType=' + respType + \
              '&timestamp=' + str(Stamp.Create())
               
    completeURL, header = Binance.SignRequest(url, payload)
    
    return Binance.SubmitRequest(completeURL, header, method)

  def StopLimitIceberg(market, side, quantity, price, stopPrice, ibQty, timeIF = 'GTC', respType = 'RESULT'):
    
    url = binanceAPI + '/order'

    tipo = 'STOP_LOSS_LIMIT'

    method = 'POST'

    clientOrderId = OrderId.Generate(market, side, 'STOPLIMIT')

    payload = 'symbol=' + market + '&side=' + side + '&type=' + tipo + '&timeInForce=' + timeIF + \
              '&quantity=' + quantity + '&price=' + price + '&newClientOrderId=' + clientOrderId + \
              '&stopPrice=' + stopPrice + '&newOrderRespType=' + respType + \
              '&icebergQty=' + ibQty + '&timestamp=' + str(Stamp.Create())
               
    completeURL, header = Binance.SignRequest(url, payload)
    
    return Binance.SubmitRequest(completeURL, header, method)

  def Cancel(market, origClientOrderId):
    
    url = binanceAPI + '/order'

    method = 'DELETE'

    clientOrderId = OrderId.GenerateCancel(market)

    payload = 'symbol=' + market + '&origClientOrderId=' + origClientOrderId + \
              '&newClientOrderId=' + clientOrderId + '&timestamp=' + str(Stamp.Create())
    
    completeURL, header = Binance.SignRequest(url, payload)
    
    return Binance.SubmitRequest(completeURL, header, method)

  def Query(market, origClientOrderId):
    
    url = binanceAPI + '/order'

    method = 'GET'

    payload = 'symbol=' + market + '&origClientOrderId=' + origClientOrderId + \
              '&timestamp=' + str(Stamp.Create())
    
    completeURL, header = Binance.SignRequest(url, payload)
    
    return Binance.SubmitRequest(completeURL, header, method)

class BinanceOcoOrder(object):

  def __init__(self):
    pass

  def New(market, side, quantity, price, stopPrice, stopLimitPrice, stopLimitTimeIF = 'GTC'):

    url = binanceAPI + '/order/oco'

    method = 'POST'

    listOrderId, limitOrderId, stopOrderId = OrderId.GenerateOcoList(market, side)

    payload = 'symbol=' + market + '&listClientOrderId=' + listOrderId + '&side=' + side + \
              '&quantity=' + quantity + '&limitClientOrderId=' + limitOrderId + \
              '&price=' + price + '&stopClientOrderId=' + stopOrderId + \
              '&stopPrice=' + stopPrice + '&stopLimitPrice=' + stopLimitPrice + \
              '&stopLimitTimeInForce=' + stopLimitTimeIF + \
              '&timestamp=' + str(Stamp.Create())

    completeURL, header = Binance.SignRequest(url, payload)

    return Binance.SubmitRequest(completeURL, header, method)

  def NewIceberg(market, side, quantity, price, stopPrice, stopLimitPrice, ibQty, stopLimitTimeIF = 'GTC'):

    url = binanceAPI + '/order/oco'

    method = 'POST'

    listOrderId, limitOrderId, stopOrderId = OrderId.GenerateOcoList(market, side)

    payload = 'symbol=' + market + '&listClientOrderId=' + listOrderId + '&side=' + side + \
              '&quantity=' + quantity + '&limitClientOrderId=' + limitOrderId + \
              '&price=' + price + '&limitIcebergQty=' + ibQty + '&stopClientOrderId=' + stopOrderId + \
              '&stopPrice=' + stopPrice + '&stopLimitPrice=' + stopLimitPrice + '&stopIcebergQty=' + ibQty + \
              '&stopLimitTimeInForce=' + stopLimitTimeIF + \
              '&timestamp=' + str(Stamp.Create())

    completeURL, header = Binance.SignRequest(url, payload)

    return Binance.SubmitRequest(completeURL, header, method)

  def Cancel(market, listClientOrderId):
    
    url = binanceAPI + '/orderList'

    method = 'DELETE'
    
    payload = 'symbol=' + market + '&listClientOrderId=' + listClientOrderId + '&timestamp=' + str(Stamp.Create())
    
    completeURL, header = Binance.SignRequest(url, payload)
    
    return  Binance.SubmitRequest(completeURL, header, method)

  def Query(listClientOrderId):
    
    url = binanceAPI + '/orderList'

    method = 'GET'
    
    payload = 'origClientOrderId=' + listClientOrderId + '&timestamp=' + str(Stamp.Create())
    
    completeURL, header = Binance.SignRequest(url, payload)
    
    return Binance.SubmitRequest(completeURL, header, method)
