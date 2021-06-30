from binance import Binance

from jsonobjects import JsonObjects


def constructFilterDict(filters):

  filterDict = {}

  for f in filters:

    if f['filterType'] == 'PRICE_FILTER':

      filterDict[f['filterType']] = {
        'minPrice' : f['minPrice'],
        'maxPrice' : f['maxPrice'],
        'tickSize' : f['tickSize']
      }
      
    elif f['filterType'] == 'PERCENT_PRICE':

      filterDict[f['filterType']] = {
        'multiplierUp' : f['multiplierUp'],
        'multiplierDown' : f['multiplierDown'],
        'avgPriceMins' : f['avgPriceMins']
      }
      
    elif f['filterType'] == 'LOT_SIZE' or f['filterType'] == 'MARKET_LOT_SIZE':

      filterDict[f['filterType']] = {
        'minQty' : f['minQty'],
        'maxQty' : f['maxQty'],
        'stepSize' : f['stepSize']
      }
      
    elif f['filterType'] == 'MIN_NOTIONAL':

      filterDict[f['filterType']] = {
        'minNotional' : f['minNotional'],
        'applyToMarket' : f['applyToMarket'],
        'avgPriceMins' : f['avgPriceMins']
      }

    elif f['filterType'] == 'ICEBERG_PARTS':

      filterDict[f['filterType']] = {
        'limit' : f['limit']
      }
      
    elif f['filterType'] == 'MAX_NUM_ORDERS':

      filterDict[f['filterType']] = {
        'maxNumOrders' : f['maxNumOrders']
      }

    elif f['filterType'] == 'MAX_NUM_ALGO_ORDERS':

      filterDict[f['filterType']] = {
        'maxNumAlgoOrders' : f['maxNumAlgoOrders']
      }

    else:

      filterDict[f['filterType']] = f

      print('log: New exchange filter found. Configure properly @exchangeinfo\constructFilterDict')

  return filterDict


class Exchange(object):

  def UpdateInfo():

    exInfo, connFlag = Binance.ExchangeInfo()

    if connFlag:

      if JsonObjects.Save(exInfo, 'exInfo'):

        message = 'Exchange information updated'

        return message

    message = '<i>Update Exchange Information Failed</i>'

    return message

  def ReadInfo():

    exInfo = JsonObjects.Load('exInfo')

    return exInfo

  def ParseFilters(market, exInfo):

    for asset in exInfo['symbols']:

      if asset['symbol'] == market:

        return constructFilterDict(asset['filters'])

  def ParsePrecisions(market, exInfo):

    for asset in exInfo['symbols']:

      if asset['symbol'] == market:

        precisions = (
                      asset['baseAssetPrecision'],
                      asset['quotePrecision'], 
                      asset['baseCommissionPrecision'],
                      asset['quoteCommissionPrecision']
                    )

        return precisions

