import json
# import pandas as pd
import hmac, hashlib
import urllib3, certifi

from orders import OrderId
from helpers import Stamp #, Helper
from credentials import Key, Secret

from connections import readTimeOut, connectTimeOut
from connections import binanceBaseEndpoint, binanceAPI, binanceSAPI


class Binance(object):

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

      head = header if header else {}

      requestResponse = http.request(method, url, headers = head, timeout = timeout)

      if requestResponse.status == 200:

        jsonRequestResponse = json.loads(requestResponse.data.decode('utf-8'))

        return jsonRequestResponse, True

      else:

        jsonRequestResponse = json.loads(requestResponse.data.decode('utf-8'))

        binanceApiMSG = str(jsonRequestResponse['msg'])

        return binanceApiMSG, False

    except Exception as e:  

      return 'HTTP Exception @Binance.SubmitRequest, {}'.format(e), False

  def GetTickers24():

    url = binanceBaseEndpoint + binanceAPI + '/ticker/24hr'
    # header = False
    # method = 'GET'

    return Binance.SubmitRequest(url, header = False, method = 'GET')

  def ExchangeInfo():

    url = binanceBaseEndpoint + binanceAPI + '/exchangeInfo'
    # header = False
    # method = 'GET'

    return Binance.SubmitRequest(url, header = False, method = 'GET')

  def GetKlines(market, interval, limit = False):

    if not limit:

      url = binanceBaseEndpoint + binanceAPI + '/klines?symbol=' + market + '&interval=' + interval

    else:

      url = binanceBaseEndpoint + binanceAPI + '/klines?symbol=' + market + '&interval=' + interval + '&limit=' + str(limit)

    # header = False
    # method = 'GET'

    return Binance.SubmitRequest(url, header = False, method = 'GET')

  def PriceTicker(market):

    url = binanceBaseEndpoint + binanceAPI + '/ticker/price?symbol=' + market
    # header = False
    # method = 'GET'

    return Binance.SubmitRequest(url, header = False, method = 'GET')


class Account(object):

  def Balance():

    url = binanceBaseEndpoint + binanceAPI + '/account'

    payload = "timestamp=" + str(Stamp.Create())    
    completeURL, header = Binance.SignRequest(url, payload)

    # method = 'GET'

    return Binance.SubmitRequest(completeURL, header, method = 'GET')

  def OpenOrders():

    url = binanceBaseEndpoint + binanceAPI + '/openOrders'

    payload = "timestamp=" + str(Stamp.Create())    
    completeURL, header = Binance.SignRequest(url, payload)

    # method = 'GET'

    return Binance.SubmitRequest(completeURL, header, method = 'GET')

# class Market(object):

#   def FreeBalance(market, assetType = 'quote'):

#     if assetType == 'quote' : asset = Helper.GetQuoteAsset(market)

#     elif assetType == 'base' : asset = Helper.GetBaseAsset(market)

#     if asset:

#       response, connFlag = Account.Balance()

#       if connFlag:

#         df = pd.DataFrame(response['balances'])

#         assetIndex = df[df['asset'] == asset].index[0]
        
#         marketFreeBalance = df.iloc[assetIndex]['free']
        
#         return marketFreeBalance

#       else: 

#         print('log: ' + str(response))

#         return False

#     else: 

#       print('log: Asset not found [@Market.FreeBalance]')

#       return False

class BinanceOrder(object):

  def Market(market, side, quantity):

    url = binanceBaseEndpoint + binanceAPI + '/order'

    tipo = 'MARKET'

    clientOrderId = OrderId.Generate(market, side, tipo)

    payload = 'symbol=' + market + '&side=' + side + '&type=' + tipo + \
              '&quantity=' + quantity + '&newClientOrderId=' + clientOrderId + \
              '&timestamp=' + str(Stamp.Create())

    completeURL, header = Binance.SignRequest(url, payload)

    # method = 'POST'

    return Binance.SubmitRequest(completeURL, header, method = 'POST')

  def Limit(market, side, quantity, price, timeIF = 'GTC'):

    url = binanceBaseEndpoint + binanceAPI + '/order'

    tipo = 'LIMIT'

    clientOrderId = OrderId.Generate(market, side, tipo)

    payload = 'symbol=' + market + '&side=' + side + '&type=' + tipo + '&timeInForce=' + timeIF + \
              '&quantity=' + quantity + '&price=' + price + '&newClientOrderId=' + clientOrderId + \
              '&timestamp=' + str(Stamp.Create())

    completeURL, header = Binance.SignRequest(url, payload)

    # method = 'POST'

    return Binance.SubmitRequest(completeURL, header, method = 'POST')

  def LimitIceberg(market, side, quantity, price, ibQty, timeIF = 'GTC'):

    url = binanceBaseEndpoint + binanceAPI + '/order'

    tipo = 'LIMIT'

    clientOrderId = OrderId.Generate(market, side, tipo)

    payload = 'symbol=' + market + '&side=' + side + '&type=' + tipo + '&timeInForce=' + timeIF + \
              '&quantity=' + quantity + '&price=' + price + '&newClientOrderId=' + clientOrderId + \
              '&icebergQty=' + ibQty + '&timestamp=' + str(Stamp.Create())

    completeURL, header = Binance.SignRequest(url, payload)

    # method = 'POST'

    return Binance.SubmitRequest(completeURL, header, method = 'POST')

  def StopLimit(market, side, quantity, price, stopPrice, timeIF = 'GTC', respType = 'RESULT'):

    url = binanceBaseEndpoint + binanceAPI + '/order'

    tipo = 'STOP_LOSS_LIMIT'

    clientOrderId = OrderId.Generate(market, side, 'STOPLIMIT')

    payload = 'symbol=' + market + '&side=' + side + '&type=' + tipo + '&timeInForce=' + timeIF + \
              '&quantity=' + quantity + '&price=' + price + '&newClientOrderId=' + clientOrderId + \
              '&stopPrice=' + stopPrice + '&newOrderRespType=' + respType + \
              '&timestamp=' + str(Stamp.Create())
               
    completeURL, header = Binance.SignRequest(url, payload)

    # method = 'POST'

    return Binance.SubmitRequest(completeURL, header, method = 'POST')

  def StopLimitIceberg(market, side, quantity, price, stopPrice, ibQty, timeIF = 'GTC', respType = 'RESULT'):

    url = binanceBaseEndpoint + binanceAPI + '/order'

    tipo = 'STOP_LOSS_LIMIT'

    clientOrderId = OrderId.Generate(market, side, 'STOPLIMIT')

    payload = 'symbol=' + market + '&side=' + side + '&type=' + tipo + '&timeInForce=' + timeIF + \
              '&quantity=' + quantity + '&price=' + price + '&newClientOrderId=' + clientOrderId + \
              '&stopPrice=' + stopPrice + '&newOrderRespType=' + respType + \
              '&icebergQty=' + ibQty + '&timestamp=' + str(Stamp.Create())
               
    completeURL, header = Binance.SignRequest(url, payload)

    # method = 'POST'

    return Binance.SubmitRequest(completeURL, header, method = 'POST')

  def Cancel(market, origClientOrderId):

    url = binanceBaseEndpoint + binanceAPI + '/order'

    clientOrderId = OrderId.GenerateCancel(market)

    payload = 'symbol=' + market + '&origClientOrderId=' + origClientOrderId + \
              '&newClientOrderId=' + clientOrderId + '&timestamp=' + str(Stamp.Create())

    completeURL, header = Binance.SignRequest(url, payload)

    # method = 'DELETE'

    return Binance.SubmitRequest(completeURL, header, method = 'DELETE')

  def Query(market, origClientOrderId):

    url = binanceBaseEndpoint + binanceAPI + '/order'

    payload = 'symbol=' + market + '&origClientOrderId=' + origClientOrderId + \
              '&timestamp=' + str(Stamp.Create())

    completeURL, header = Binance.SignRequest(url, payload)

    # method = 'GET'

    return Binance.SubmitRequest(completeURL, header, method = 'GET')


class BinanceOcoOrder(object):

  def New(market, side, quantity, price, stopPrice, stopLimitPrice, stopLimitTimeIF = 'GTC'):

    url = binanceBaseEndpoint + binanceAPI + '/order/oco'

    listOrderId, limitOrderId, stopOrderId = OrderId.GenerateOcoList(market, side)

    payload = 'symbol=' + market + '&listClientOrderId=' + listOrderId + '&side=' + side + \
              '&quantity=' + quantity + '&limitClientOrderId=' + limitOrderId + \
              '&price=' + price + '&stopClientOrderId=' + stopOrderId + \
              '&stopPrice=' + stopPrice + '&stopLimitPrice=' + stopLimitPrice + \
              '&stopLimitTimeInForce=' + stopLimitTimeIF + \
              '&timestamp=' + str(Stamp.Create())

    completeURL, header = Binance.SignRequest(url, payload)

    # method = 'POST'

    return Binance.SubmitRequest(completeURL, header, method = 'POST')

  def NewIceberg(market, side, quantity, price, stopPrice, stopLimitPrice, ibQty, stopLimitTimeIF = 'GTC'):

    url = binanceBaseEndpoint + binanceAPI + '/order/oco'

    listOrderId, limitOrderId, stopOrderId = OrderId.GenerateOcoList(market, side)

    payload = 'symbol=' + market + '&listClientOrderId=' + listOrderId + '&side=' + side + \
              '&quantity=' + quantity + '&limitClientOrderId=' + limitOrderId + \
              '&price=' + price + '&limitIcebergQty=' + ibQty + '&stopClientOrderId=' + stopOrderId + \
              '&stopPrice=' + stopPrice + '&stopLimitPrice=' + stopLimitPrice + '&stopIcebergQty=' + ibQty + \
              '&stopLimitTimeInForce=' + stopLimitTimeIF + \
              '&timestamp=' + str(Stamp.Create())

    completeURL, header = Binance.SignRequest(url, payload)

    # method = 'POST'

    return Binance.SubmitRequest(completeURL, header, method = 'POST')

  def Cancel(market, listClientOrderId):

    url = binanceBaseEndpoint + binanceAPI + '/orderList'

    payload = 'symbol=' + market + '&listClientOrderId=' + listClientOrderId + '&timestamp=' + str(Stamp.Create())

    completeURL, header = Binance.SignRequest(url, payload)

    # method = 'DELETE'

    return  Binance.SubmitRequest(completeURL, header, method = 'DELETE')

  def Query(listClientOrderId):

    url = binanceBaseEndpoint + binanceAPI + '/orderList'

    payload = 'origClientOrderId=' + listClientOrderId + '&timestamp=' + str(Stamp.Create())

    completeURL, header = Binance.SignRequest(url, payload)

    # method = 'GET'

    return Binance.SubmitRequest(completeURL, header, method = 'GET')


class BinanceLiquidSwap():

  def ListAllSwapPools():

    url = binanceBaseEndpoint + binanceSAPI + '/bswap/pools'

    payload = "timestamp=" + str(Stamp.Create())

    completeURL, header = Binance.SignRequest(url, payload)

    return Binance.SubmitRequest(completeURL, header, method = 'GET')

  def RequestQuote(quoteAsset, baseAsset, quoteQty):

    url = binanceBaseEndpoint + binanceSAPI + '/bswap/quote'

    payload = 'quoteAsset=' + quoteAsset + '&baseAsset=' + baseAsset + '&quoteQty=' + quoteQty + \
              '&timestamp=' + str(Stamp.Create())

    completeURL, header = Binance.SignRequest(url, payload)

    return Binance.SubmitRequest(completeURL, header, method = 'GET')

  def Swap(quoteAsset, baseAsset, quoteQty):

    url = binanceBaseEndpoint + binanceSAPI + '/bswap/swap'

    payload = 'quoteAsset=' + quoteAsset + '&baseAsset=' + baseAsset + '&quoteQty=' + quoteQty + \
              '&timestamp=' + str(Stamp.Create())

    completeURL, header = Binance.SignRequest(url, payload)

    return Binance.SubmitRequest(completeURL, header, method = 'POST')

