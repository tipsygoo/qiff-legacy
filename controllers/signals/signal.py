import json
from datetime import datetime as dt

from common.helper import removeExtensions

from filesystem.interface import listDir

from config.pdt.directories import ACTIVE_SIGNAL_PATH


class Signal():

  def Construct(sinalPair):

    signal = { sinalPair: {
                            'time_created' : dt.now(), 
                            'time_finished' : 'NaN',
                            'exchange' : {},
                            'trade' : {
                                       'stage' : 0,
                                       'test_stage' : 0,
                                       'quote_asset' : 'NaN',
                                       'quantity' : -1,
                                       'iceberg_splits' : 0
                                      },
                            'arbitrage' : {
                                            'buy' : {},
                                            'sell' : {},
                                            'swap' : {},
                                            'margin' : -1
                                          },
                            'buy_order' : [{
                                            'stage' : 0,
                                            'quantity' : -1,
                                            'order_type' : 'NaN',
                                            'order_id' : 'NaN',
                                            'client_id' : 'NaN',
                                            'price' :'-1',
                                            'executed_quantity' : -1,
                                            'cml_quote_quantity' : -1,
                                            'execution_time' : 'NaN',
                                            'error_log' : { 'errors' : 'NaN', 'notify' : True }
                                          }],
                            'sell_order' : [{
                                            'stage' : 0,
                                            'quantity' : -1,
                                            'order_type' : 'NaN',
                                            'order_id' : 'NaN',
                                            'client_id' : 'NaN',
                                            'price' : '-1',
                                            'executed_quantity' : -1,
                                            'cml_quote_quantity' : -1,
                                            'execution_time' : 'NaN',
                                            'error_log' : { 'errors' : 'NaN', 'notify' : True }
                                          }],
                            'swap_order' : [{
                                            'stage' : 0,
                                            'quantity' : -1,
                                            'order_type' : 'NaN',
                                            'order_id' : 'NaN',
                                            'client_id' : 'NaN',
                                            'price' : '-1',
                                            'executed_quantity' : -1,
                                            'cml_quote_quantity' : -1,
                                            'execution_time' : 'NaN',
                                            'error_log' : { 'errors' : 'NaN', 'notify' : True }
                                          }],
                            'summary' : {
                                          'duration' : 'NaN',
                                          'invested_amount' : 'NaN',
                                          'returned_amount' : 'NaN',
                                          'fees' : 'NaN',
                                          'profit' : 'NaN'
                                        }
                          }
              }

    return signal

  def GetList():

    signalsList = listDir(ACTIVE_SIGNAL_PATH)

    signalsList = [signal for signal in signalsList if signal.endswith('json')]

    signalsList = removeExtensions(signalsList)

    return signalsList

  def Save(signal, signalPair):

    filename = signalPair + '.json'

    dump = json.dumps(signal)

    try:

      with open(ACTIVE_SIGNAL_PATH + '/' + filename, 'w') as f:

        f.write(dump)

    except Exception as e:

      print('Signal file not saved: ' + filename, str(e))

  def SaveData(signalData, signalPair):

    filename = signalPair + '.json'

    jsonSignal = {signalPair : signalData}

    dump = json.dumps(jsonSignal)

    try:

      with open(ACTIVE_SIGNAL_PATH + '/' + filename, 'w') as f:

        f.write(dump)

    except Exception as e:

      print('Signal data not saved: ' + filename, str(e))

  def SaveSwapData(signalData, signalPair):

    filename = signalPair + '.swap'

    jsonSignal = {signalPair : signalData['swap_order']}

    dump = json.dumps(jsonSignal)

    try:

      with open(ACTIVE_SIGNAL_PATH + '/' + filename, 'w') as f:

        f.write(dump)

    except Exception as e:

      print('Signal swap data not saved: ' + filename, str(e))

  def Read(fileName):

    try:

      with open(ACTIVE_SIGNAL_PATH + '/' + fileName) as f:

        jsonData = json.load(f)

      return jsonData

    except Exception as e:

      print('error: Could not open sniff file => ' + fileName, str(e))

      return False

  def Load(signalPair):

    fileName = signalPair + '.json'

    sniffJson = Signal.Read(fileName)

    return sniffJson[signalPair] if sniffJson else False

  def LoadSwapFile(signalPair):

    fileName = signalPair + '.swap'

    swapJson = Signal.Read(fileName)

    return swapJson[signalPair] if swapJson else False

  def SetFinishTime(signalData, timestamp):

    signalData['time_finished'] = timestamp

    return signalData

  def ReadEndTime(signalData):

    timestamp = signalData['time_finished']

    return timestamp

  def ReadStartTime(signalData):

    timestamp = signalData['time_created']

    return timestamp

  def SetSummary(signalData, tradeDuration, investedAmount, returnedAmount, fees, profit):

    signalData['summary']['duration'] = tradeDuration
    signalData['summary']['invested_amount'] = investedAmount
    signalData['summary']['returned_amount'] = returnedAmount
    signalData['summary']['fees'] = fees
    signalData['summary']['profit'] = profit

    return signalData

  def SetProfit(signalData, profit):

    signalData['summary']['profit'] = profit

    return signalData

  def ReadSummaryProfit(signalData):

    percent = signalData['summary']['profit']

    return percent

  def ReadSummaryDuration(signalData):

    duration = signalData['summary']['duration']

    return duration


class RawSignal():

  def BuyData(signal):

    buyMarket = signal[1]
    buyPrice = signal[2]

    return buyMarket, buyPrice

  def SellData(signal):

    sellMarket = signal[4]
    sellPrice = signal[5]

    return sellMarket, sellPrice

  def SwapData(signal):

    swapSide = signal[6]
    swapMarket = signal[7]
    swapPrice = signal[8]

    return swapMarket, swapPrice, swapSide

  def Margin(signal):

    margin = signal[9]

    return margin

  def BuyMarket(signal):

    buyMarket = signal[1]

    return buyMarket

  def SellMarket(signal):

    sellMarket = signal[4]

    return sellMarket

  def SwapMarket(signal):

    swapMarket = signal[7]

    return swapMarket

  def CreateSignalPair(signal):

    buyMarket = signal[1]
    sellMarket = signal[4]

    signalPair = buyMarket + ' ' + sellMarket

    return signalPair

