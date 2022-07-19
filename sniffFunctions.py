import json

from common.helpers import Helper, Stamp

from filesystem.interface import listDir

# from sniffbasedataprocessing import BaseData

from config.cft.directories import ACTIVE_SNIFF_PATH
from config.cft.indicators import ALL_INTERVALS, BASE_INTERVALS
from config.cft.assets import BASE_MARKET


class Sniff():

  def Construct(market):

    # baseData = BaseData.Get()

    intervalDict = {}

    indicatorsDict = {
                        'ema_ref' : {'n' : -1, 'value' : -1},
                        'ema_support' : {
                                          'high' : {'n' : -1, 'value' : -1}, 
                                          'low'  : {'n' : -1, 'value' : -1} 
                                        }, 
                        'rsi' : {
                                  'last_value' : -1,
                                  'direction' : -1
                                },
                        'macd' : {
                                  'cicle' : -1,
                                  'cross_level' : -1,
                                  'direction' : -1
                                }
                      }

    sentiment = { 'movement' : 'NaN', 'level' : -1 }

    normSentiment = { 'movement' : 'NaN', 'level' : -1 }

    normIndicators = {
                      'rsi' : {
                                'last_value' : -1 ,
                                'direction' : -1
                              },
                      'macd' : {
                                'cicle' : -1,
                                'cross_level' : -1,
                                'direction' : -1
                                }
                      }

    normDict = { 'price' : -1, 'indicators' : normIndicators, 'sentiment' : normSentiment }

    for interval in ALL_INTERVALS:

      intervalDict[interval] = {
                                'max' : -1, 
                                'min' : -1,
                                'indicators' : indicatorsDict,
                                'sentiment' : sentiment,
                                'normalization' : normDict
                               }

    sniff = { market : {
                        'time_created' : Stamp.Create(), 
                        'time_finished' : 'NaN',
                        'avg_change' : 0,
                        'change' : 0,
                        'swiping_position' : -1,
                        'exchange' : {},
                        'base_data' : {
                                        'market' : BASE_MARKET,
                                        'updated_on' : '', # baseData['updated_on'] ,
                                        'price' :  '', # baseData['price'],
                                        'interval' : BASE_INTERVALS[-1]
                                      },
                        'intervals' : intervalDict,
                        'trade' : {
                                    'live' : False,
                                    'status' : 0,
                                    'starting_index' : -1,
                                    'starting_price' : -1,
                                    'quantity' : -1,
                                    'max_price' : -1,
                                    'min_price' : -1,
                                    'iceberg_splits' : 0,
                                    'target' : { 'value' : -1, 'reached' : False, 'exit_mode' : 'IMMEDIATE' },
                                    'stoplimit' : { 'stoploss' : -1, 'limit' : -1, 'reached' : False },
                                    'dragback' : { 'threshold' : -1, 'value' : -1, 'reached' : False },
                                    'klines_closed' : 0,
                                    'label' : 'NaN'
                                  },
                        'buy_order' : [{
                                        'status' : 0,
                                        'order_type' : 'NaN',
                                        'order_id' : 'NaN',
                                        'client_id' : 'NaN',
                                        'price' :'-1',
                                        'executed_quantity' : '-1',
                                        'execution_time' : 'NaN',
                                        'error_log' : { 'errors' : 'NaN', 'notify' : True }
                                      }],
                        'sell_order' :  [{
                                          'status' : 0,
                                          'target' : '-1',
                                          'trailing' : False,
                                          'previous_target' : '-1',
                                          'order_type' : 'NaN',
                                          'order_list_id' : 'NaN',
                                          'client_list_id' : 'NaN',
                                          'order_limit_id' : 'NaN',
                                          'client_limit_id' : 'NaN',
                                          'limit_type' : 'NaN',
                                          'limit_status' : 'NaN',
                                          'price' : '-1',
                                          'limit_exe_qty' : '-1',
                                          'order_stop_id' : 'NaN',
                                          'client_stop_id' : 'NaN',
                                          'stop_type' : 'NaN',
                                          'stop_status' : 'NaN',
                                          'stop' : '-1',
                                          'limit' : '-1',
                                          'stop_exe_qty' : '-1',
                                          'cancel_id' : 'NaN',
                                          'execution_time' : 'NaN',
                                          'error_log' : { 'errors' : 'NaN', 'notify' : True }
                                        }],
                        'summary' : {
                                      'condition' : 'NaN',
                                      'duration' : 'NaN',
                                      'total_commission' : 'NaN',
                                      'invested_amount' : 'NaN',
                                      'returned_amount' : 'NaN',
                                      'percent' : 'NaN'
                                    }
                       }
                  }

    for baseInterval in BASE_INTERVALS:

      sniff[market]['intervals'][baseInterval] = '' #baseData['intervals'][baseInterval]

    return sniff

  def GetList():

    sniffList = listDir(ACTIVE_SNIFF_PATH)

    sniffList = Helper.RemoveJsonExtension(sniffList)

    return sniffList

  def Save(sniff, market):

    filename = market + '.json'

    dump = json.dumps(sniff)

    try:

      with open(ACTIVE_SNIFF_PATH + '/' + filename, 'w') as f:

        f.write(dump)

    except Exception as e:

      print('Sniff file not saved: ' + filename, str(e))

  def SaveData(sniffData, market):

    filename = market + '.json'

    jsonSniffer = { market : sniffData }

    dump = json.dumps(jsonSniffer)

    try:

      with open(ACTIVE_SNIFF_PATH + '/' + filename, 'w') as f:

        f.write(dump)

    except Exception as e:

      print('Sniff data not saved: ' + filename, str(e))

  def Read(fileName):

    try:

      with open(ACTIVE_SNIFF_PATH + '/' + fileName) as f:

        jsonData = json.load(f)

      return jsonData

    except Exception as e:

      print('error: Could not open sniff file => ' + fileName, str(e))

      return False

  def Load(market):

    fileName = market + '.json'

    sniffJson = Sniff.Read(fileName)

    return sniffJson[market] if sniffJson else False

  def SetSummary(sniffData, condition, duration, comission, investedAmount, returnedAmount, percent):

    sniffData['summary']['condition'] = condition

    sniffData['summary']['duration'] = duration

    sniffData['summary']['total_commission'] = comission

    sniffData['summary']['invested_amount'] = investedAmount

    sniffData['summary']['returned_amount'] = returnedAmount

    sniffData['summary']['percent'] = percent

    return sniffData

  def SetSummaryCondition(sniffData, condition):

    sniffData['summary']['condition'] = condition

    return sniffData

  def SetFinishTime(sniffData, time):

    sniffData['time_finished'] = time

    return sniffData

  def SetAvgChange(sniffData, avgChange):

    sniffData['avg_change'] = avgChange

    return sniffData

  def SetMarketChange(sniffData, percentChange):

    sniffData['change'] = percentChange

    return sniffData

  def SetSwipingPosition(sniffData, position):

    sniffData['swiping_position'] = position

    return sniffData

  def ReadTimeCreated(sniffData):

    timeCreated = sniffData['time_created']

    return timeCreated

  def ReadTimeFinished(sniffData):

    timeFinished = sniffData['time_finished']

    return timeFinished

  def ReadAvgChange(sniffData):

    avgChange = sniffData['avg_change']

    return avgChange

  def ReadMarketChange(sniffData):

    marketChange = sniffData['change']

    return marketChange

  def ReadSwipingPosition(sniffData):

    position = sniffData['swiping_position']

    return position

  def ReadSummaryDuration(sniffData):

    duration = sniffData['summary']['duration']

    return duration

  def ReadSummaryPercent(sniffData):

    percent = sniffData['summary']['percent']

    return percent

  def ReadSummaryInvestedAmount(sniffData):

    investedAmount = sniffData['summary']['invested_amount']

    return investedAmount

  def ReadSummaryReturnedAmount(sniffData):

    returnedAmount = sniffData['summary']['returned_amount']

    return returnedAmount

