from binance import Binance

from filesystem.files_io import readPickle, writePickle

from config.cft.directories import EXCHANGE_INFO_PATH


def constructRateLimitsDict(rateLimits):

  limits = {}

  for l in rateLimits:

    limits[l['rateLimitType'] + '_' + l['interval']] = {
      'interval' : l['interval'],
      'intervalNum' : l['intervalNum'],
      'limit' : l['limit']
    }

  return limits

def constructPrecisionsDict(info):

  precisions = {}

  precisions['baseAsset'] = info['baseAssetPrecision']
  precisions['quote'] = info['quotePrecision']
  precisions['quoteAsset'] = info['quoteAssetPrecision']
  precisions['baseCommission'] = info['baseCommissionPrecision']
  precisions['quoteCommission'] = info['quoteCommissionPrecision']

  return precisions

def constructFlagsDict(info):

  flags = {}

  flags['icebergAllowed'] = info['icebergAllowed']
  flags['ocoAllowed'] = info['ocoAllowed']
  flags['quoteOrderQtyMarketAllowed'] = info['quoteOrderQtyMarketAllowed']
  flags['isSpotTradingAllowed'] = info['isSpotTradingAllowed']
  flags['isMarginTradingAllowed'] = info['isMarginTradingAllowed']

  return flags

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

    elif f['filterType'] == 'MAX_POSITION':

      filterDict[f['filterType']] = {
        'maxPosition' : f['maxPosition']
      }

    else:

      filterDict[f['filterType']] = f

      print('New exchange filter found, ' + f['filterType'])

  return filterDict


class ExchangeInfo():

  def Exchange(exInfo):

    limits = constructRateLimitsDict(exInfo['rateLimits'])

    exchange = {
      'timezone' : exInfo['timezone'],
      'serverTime' : exInfo['serverTime'],
      'rateLimits' : limits
    }

    return exchange

  def Symbols(exInfo):

    symbols = {}

    for symbol in exInfo['symbols']:

        symbols[symbol['symbol']] = {
          'status' : symbol['status'],
          'precisions' : constructPrecisionsDict(symbol),
          'orderTypes' : symbol['orderTypes'],
          'allowed' : constructFlagsDict(symbol),
          'filters' : constructFilterDict(symbol['filters'])
        }

    return symbols


class Exchange(object):

  def UpdateInfo():

    exInfo, connFlag = Binance.ExchangeInfo()

    if connFlag:

      writePickle(EXCHANGE_INFO_PATH, 'symbols', ExchangeInfo.Symbols(exInfo))
      writePickle(EXCHANGE_INFO_PATH, 'exchange', ExchangeInfo.Exchange(exInfo))

      return 'Exchange information updated'

    return '<i>Update Exchange Information Failed</i>'

  def Symbols():

    return readPickle(EXCHANGE_INFO_PATH, 'symbols')

  def Info():

    return readPickle(EXCHANGE_INFO_PATH, 'exchange')

  def MarketFilters(market, exInfo):

    try:

      filters = exInfo[market]['filters']

      return filters

    except:

      return {}

  def MarketPrecisions(market, exInfo):

    try:

      precisions = exInfo[market]['precisions']

      return precisions

    except:

      return {}

