import json
import hmac, hashlib
import urllib3, certifi

from orders import OrderId
from utilities.helpers import Stamp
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

  def SubmitRequest(url, method, header = {}):

    timeout = urllib3.Timeout(connect = connectTimeOut, read = readTimeOut)

    http = urllib3.PoolManager(cert_reqs = 'CERT_REQUIRED', ca_certs = certifi.where())

    try:

      requestResponse = http.request(method, url, headers = header, timeout = timeout)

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

    return Binance.SubmitRequest(url, method = 'GET')

  def ExchangeInfo():

    url = binanceBaseEndpoint + binanceAPI + '/exchangeInfo'

    return Binance.SubmitRequest(url, method = 'GET')

  def GetKlines(market, interval, limit = False):

    url = binanceBaseEndpoint + binanceAPI + '/klines?symbol=' + market + '&interval=' + interval

    url = url if not limit else url + '&limit=' + str(limit)

    return Binance.SubmitRequest(url, method = 'GET')

  def PriceTicker(market):

    url = binanceBaseEndpoint + binanceAPI + '/ticker/price?symbol=' + market

    return Binance.SubmitRequest(url, method = 'GET')

  def OrderBook(market, limit = False):

    url = binanceBaseEndpoint + binanceAPI + '/depth?symbol=' + market

    url = url if not limit else url + '&limit=' + str(limit)

    return Binance.SubmitRequest(url, method = 'GET')

class BinanceAccount(object):

  def Balance():

    url = binanceBaseEndpoint + binanceAPI + '/account'

    payload = "timestamp=" + str(Stamp.Create())    
    completeURL, header = Binance.SignRequest(url, payload)

    return Binance.SubmitRequest(completeURL, method = 'GET', header = header)

  def OpenOrders():

    url = binanceBaseEndpoint + binanceAPI + '/openOrders'

    payload = "timestamp=" + str(Stamp.Create())    
    completeURL, header = Binance.SignRequest(url, payload)

    return Binance.SubmitRequest(completeURL, method = 'GET', header = header)


class BinanceOrder(object):

  def Market(market, side, quantity):

    url = binanceBaseEndpoint + binanceAPI + '/order'

    tipo = 'MARKET'

    clientOrderId = OrderId.Generate(market, side, tipo)

    payload = 'symbol=' + market + '&side=' + side + '&type=' + tipo + \
              '&quantity=' + quantity + '&newClientOrderId=' + clientOrderId + \
              '&timestamp=' + str(Stamp.Create())

    completeURL, header = Binance.SignRequest(url, payload)

    return Binance.SubmitRequest(completeURL, method = 'POST', header = header)

  def Limit(market, side, quantity, price, timeIF = 'GTC'):

    url = binanceBaseEndpoint + binanceAPI + '/order'

    tipo = 'LIMIT'

    clientOrderId = OrderId.Generate(market, side, tipo)

    payload = 'symbol=' + market + '&side=' + side + '&type=' + tipo + '&timeInForce=' + timeIF + \
              '&quantity=' + quantity + '&price=' + price + '&newClientOrderId=' + clientOrderId + \
              '&timestamp=' + str(Stamp.Create())

    completeURL, header = Binance.SignRequest(url, payload)

    return Binance.SubmitRequest(completeURL, method = 'POST', header = header)

  def LimitIceberg(market, side, quantity, price, ibQty, timeIF = 'GTC'):

    url = binanceBaseEndpoint + binanceAPI + '/order'

    tipo = 'LIMIT'

    clientOrderId = OrderId.Generate(market, side, tipo)

    payload = 'symbol=' + market + '&side=' + side + '&type=' + tipo + '&timeInForce=' + timeIF + \
              '&quantity=' + quantity + '&price=' + price + '&newClientOrderId=' + clientOrderId + \
              '&icebergQty=' + ibQty + '&timestamp=' + str(Stamp.Create())

    completeURL, header = Binance.SignRequest(url, payload)

    return Binance.SubmitRequest(completeURL, method = 'POST', header = header)

  def StopLimit(market, side, quantity, price, stopPrice, timeIF = 'GTC', respType = 'RESULT'):

    url = binanceBaseEndpoint + binanceAPI + '/order'

    tipo = 'STOP_LOSS_LIMIT'

    clientOrderId = OrderId.Generate(market, side, 'STOPLIMIT')

    payload = 'symbol=' + market + '&side=' + side + '&type=' + tipo + '&timeInForce=' + timeIF + \
              '&quantity=' + quantity + '&price=' + price + '&newClientOrderId=' + clientOrderId + \
              '&stopPrice=' + stopPrice + '&newOrderRespType=' + respType + \
              '&timestamp=' + str(Stamp.Create())
               
    completeURL, header = Binance.SignRequest(url, payload)

    return Binance.SubmitRequest(completeURL, method = 'POST', header = header)

  def StopLimitIceberg(market, side, quantity, price, stopPrice, ibQty, timeIF = 'GTC', respType = 'RESULT'):

    url = binanceBaseEndpoint + binanceAPI + '/order'

    tipo = 'STOP_LOSS_LIMIT'

    clientOrderId = OrderId.Generate(market, side, 'STOPLIMIT')

    payload = 'symbol=' + market + '&side=' + side + '&type=' + tipo + '&timeInForce=' + timeIF + \
              '&quantity=' + quantity + '&price=' + price + '&newClientOrderId=' + clientOrderId + \
              '&stopPrice=' + stopPrice + '&newOrderRespType=' + respType + \
              '&icebergQty=' + ibQty + '&timestamp=' + str(Stamp.Create())
               
    completeURL, header = Binance.SignRequest(url, payload)

    return Binance.SubmitRequest(completeURL, method = 'POST', header = header)

  def Cancel(market, origClientOrderId):

    url = binanceBaseEndpoint + binanceAPI + '/order'

    clientOrderId = OrderId.GenerateCancel(market)

    payload = 'symbol=' + market + '&origClientOrderId=' + origClientOrderId + \
              '&newClientOrderId=' + clientOrderId + '&timestamp=' + str(Stamp.Create())

    completeURL, header = Binance.SignRequest(url, payload)

    return Binance.SubmitRequest(completeURL, method = 'DELETE', header = header)

  def Query(market, origClientOrderId):

    url = binanceBaseEndpoint + binanceAPI + '/order'

    payload = 'symbol=' + market + '&origClientOrderId=' + origClientOrderId + \
              '&timestamp=' + str(Stamp.Create())

    completeURL, header = Binance.SignRequest(url, payload)

    return Binance.SubmitRequest(completeURL, method = 'GET', header = header)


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

    return Binance.SubmitRequest(completeURL, method = 'POST', header = header)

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

    return Binance.SubmitRequest(completeURL, method = 'POST', header = header)

  def Cancel(market, listClientOrderId):

    url = binanceBaseEndpoint + binanceAPI + '/orderList'

    payload = 'symbol=' + market + '&listClientOrderId=' + listClientOrderId + '&timestamp=' + str(Stamp.Create())

    completeURL, header = Binance.SignRequest(url, payload)

    return  Binance.SubmitRequest(completeURL, method = 'DELETE', header = header)

  def Query(listClientOrderId):

    url = binanceBaseEndpoint + binanceAPI + '/orderList'

    payload = 'origClientOrderId=' + listClientOrderId + '&timestamp=' + str(Stamp.Create())

    completeURL, header = Binance.SignRequest(url, payload)

    return Binance.SubmitRequest(completeURL, method = 'GET', header = header)


class BinanceLiquidSwap():

  def ListAllSwapPools():

    url = binanceBaseEndpoint + binanceSAPI + '/bswap/pools'

    payload = "timestamp=" + str(Stamp.Create())

    completeURL, header = Binance.SignRequest(url, payload)

    return Binance.SubmitRequest(completeURL, method = 'GET', header = header)

  def RequestQuote(quoteAsset, baseAsset, quoteQty):

    url = binanceBaseEndpoint + binanceSAPI + '/bswap/quote'

    payload = 'quoteAsset=' + quoteAsset + '&baseAsset=' + baseAsset + '&quoteQty=' + quoteQty + \
              '&timestamp=' + str(Stamp.Create())

    completeURL, header = Binance.SignRequest(url, payload)

    return Binance.SubmitRequest(completeURL, method = 'GET', header = header)

  def Swap(quoteAsset, baseAsset, quoteQty):

    url = binanceBaseEndpoint + binanceSAPI + '/bswap/swap'

    payload = 'quoteAsset=' + quoteAsset + '&baseAsset=' + baseAsset + '&quoteQty=' + quoteQty + \
              '&timestamp=' + str(Stamp.Create())

    completeURL, header = Binance.SignRequest(url, payload)

    return Binance.SubmitRequest(completeURL, method = 'POST', header = header)

