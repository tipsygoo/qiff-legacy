from datetime import datetime as dt

from labels import LBL
from notify import Notify

from common.formatting import Text
from common.helpers import Stamp

from binance import Binance

from blacklisting import daysThreshold, BlackList, WhiteList

from filesystem.interface import listDir, removeFile, removeFolderRecursively
from filesystem.files_io import readJson, writeJson

from sniffFunctions import Sniff
from snifftradeFunctions import SniffTradeRead

from config.cft.assets import MINIMUN_ASSET_PRICE
from config.cft.directories import ACTIVE_SNIFF_PATH, TEMP_SNIFF_DATA_PATH, JSON_OBJECTS_FOLDER


class TopObject(object):

  def CreateNewDic(topArray):

    topDictArray = TopObject.UpdateArray(topArray)

    newTopDic = {
                 'timestamp' : Stamp.Create(),
                 'assets' : topDictArray
                }

    return newTopDic

  def UpdateArray(topArray):

    topDictArray = []

    if topArray:

      for i in range(0, len(topArray[0])):

        topDict = {}    

        topDict["Symbol"] = str(topArray[0][i])

        topDict["Current Price"] = topArray[1][i]

        topDict["Percent Changed"] = topArray[2][i]    

        topDictArray.append(topDict)
    return topDictArray

  def Dump(jsonObject, topArray):

    newTopDic = TopObject.CreateNewDic(topArray)

    jsonObject['top_assets'].append(newTopDic)

    if len(jsonObject['top_assets']) > 2:

      del jsonObject['top_assets'][0]

    writeJson(JSON_OBJECTS_FOLDER, 'top.json', jsonObject)

    return jsonObject

  def GetAllInfo():

    jsonObject = readJson(JSON_OBJECTS_FOLDER, 'top.json')

    topSymbols = [] ; topPercentChange = []

    if jsonObject['top_assets']:

      timestamp = jsonObject['top_assets'][-1]['timestamp']

      assets = jsonObject['top_assets'][-1]['assets']

      for asset in assets:

        topSymbols.append(asset['Symbol'])

        topPercentChange.append(asset['Percent Changed'])

    return timestamp, topSymbols, topPercentChange

  def GetMarketsList():

    jsonObject = readJson(JSON_OBJECTS_FOLDER, 'top.json')

    markets = []

    if jsonObject['top_assets']:
      assets = jsonObject['top_assets'][-1]['assets']

      for asset in assets:

        markets.append(asset['Symbol'])

    return markets

  def GetMarketsPercentChange():

    jsonObject = readJson(JSON_OBJECTS_FOLDER, 'top.json')

    percentChange = []

    if jsonObject['top_assets']:

      assets = jsonObject['top_assets'][-1]['assets']

      for asset in assets:

        percentChange.append(asset['Percent Changed'])

    return percentChange

  def TimeStamp():
    jsonObject = readJson(JSON_OBJECTS_FOLDER, 'top.json')

    if jsonObject['top_assets']:

      currentTimeStamp = jsonObject['top_assets'][-1]['timestamp']

      return currentTimeStamp

    return 0


class TimeDiff(object):

  def Evaluate(closedTime):

    now = dt.now()

    tickerTime = dt.fromtimestamp(closedTime/1000)

    delta = now - tickerTime

    if delta.days == 0 and delta.seconds <= 240:

      return True

    return False


class Tops(object):

  def Classify(currentAssets, blkPairs, blkObject, whtPairs):

    newBlkItemFlag = False

    ageVerification = True

    for market in currentAssets[0]:

      if market not in blkPairs and market not in whtPairs:

        response, submitFlag = Binance.GetKlines(market, '1d')

        if submitFlag:

          age = len(response)

          if not age > daysThreshold:

            newObject = BlackList.AddNewMarket(market, age, blkObject)

            writeJson(JSON_OBJECTS_FOLDER, 'blk.json', newObject)

            newBlkItemFlag = True

          else:

            newObject = WhiteList.AddNewMarket(market, whtPairs)

            writeJson(JSON_OBJECTS_FOLDER, 'wht.json', newObject)

        else:

          print('error: Age verification failed @TopMarkets ' + response)

          ageVerification = False

          message = Notify.SetMessage(['Age verification failed @TopMarkets'])

          Notify.Send(message)

    return newBlkItemFlag, ageVerification

  def RemoveBlkPairsFromDF(df, blkMarkets):

    sub_df = df.copy()

    for market in blkMarkets: 

        sub_df = sub_df[sub_df[LBL.symbol] != market]

    return sub_df

  def RemoveActiveSniffersFromTopMarkets(activeSniffers, topMarkets, topPercentChange):

    newMarkets = [] ; newPercentChange = []

    if topMarkets:

      for market, percentChange in zip(topMarkets, topPercentChange):

        if market not in activeSniffers:

          newMarkets.append(market)

          newPercentChange.append(percentChange)

    return newMarkets, newPercentChange

  def TimeStampAndElapsedSeconds():

    topsTimeStamp = TopObject.TimeStamp()

    elapsedTime = dt.now() - dt.fromtimestamp(topsTimeStamp/1000)

    return topsTimeStamp, elapsedTime.seconds

  def ElapsedSecondsFromTimeStamp(timeStamp):

    elapsedTime = dt.now() - dt.fromtimestamp(timeStamp/1000)

    return elapsedTime.seconds

  def RemoveGhostMarkets(markets, ns):

    removedMarkets = []

    for market in markets:

      sniffData = Sniff.Load(market)

      if market not in ns.topMarkets and SniffTradeRead.Status(sniffData) == 0:

        message = ''

        if removeFile(market + '.json', ACTIVE_SNIFF_PATH):

          removedMarkets.append(market)

          message = Text.CYAN + 'Ghost market eliminated ' + market + Text.END

        if market in listDir(TEMP_SNIFF_DATA_PATH):

          removeFolderRecursively(market, TEMP_SNIFF_DATA_PATH)

          message = Text.CYAN + 'Ghost market and temp data eliminated ' + market + Text.END

        message and print(message)

    return removedMarkets

  def RemainingMarkets(markets, removedMarkets):

    if removedMarkets:

      for market in removedMarkets:

        markets.remove(market)

    return markets


class Filter(object):

  def HighVols(df, blkMarkets, quoteAssets):   

    symbol = []

    percentChanged = []

    currentPrice = []

    topArray = []

    if blkMarkets: 

      df = Tops.RemoveBlkPairsFromDF(df, blkMarkets)

    for quoteAsset in quoteAssets:

      idx = len(quoteAsset)

      quoteAssetDF = df[df[LBL.symbol].str[-idx:] == quoteAsset]

      baseVolLowTh = quoteAssetDF[LBL.baV].quantile(0.8)  #0.75 # 0.5

      quoteVolLowTh = quoteAssetDF[LBL.qaV].quantile(0.5)

      countLowTh = quoteAssetDF[LBL.cnt].quantile(0.5)

      for n in range(0, quoteAssetDF.shape[0]):

        if (
            quoteAssetDF.iloc[n][LBL.lastP] > MINIMUN_ASSET_PRICE[quoteAsset]
            and quoteAssetDF.iloc[n][LBL.lastP] < quoteAssetDF.iloc[n][LBL.askP]
            and quoteAssetDF.iloc[n][LBL.baV] > baseVolLowTh
            and quoteAssetDF.iloc[n][LBL.qaV] > quoteVolLowTh
            and quoteAssetDF.iloc[n][LBL.cnt] > countLowTh
           ):

          timeDiffFlag = TimeDiff.Evaluate(quoteAssetDF.iloc[n][LBL.Ctime])

          if timeDiffFlag:

            symbol.append(quoteAssetDF.iloc[n][LBL.symbol])

            currentPrice.append(quoteAssetDF.iloc[n][LBL.lastP])

            percentChanged.append(quoteAssetDF.iloc[n][LBL.pChP])

          else:

            print('log: Ticker out of time range' + ' ' + quoteAssetDF.iloc[n][LBL.symbol])

    if symbol:

      topArray = [symbol, currentPrice, percentChanged]

    return topArray

  def QuoteVolWindow(df, blkMarkets, quoteAssets):   

    symbol = []

    percentChanged = []

    currentPrice = []

    topArray = []

    if blkMarkets: 

      df = Tops.RemoveBlkPairsFromDF(df, blkMarkets)

    for quoteAsset in quoteAssets:

      idx = len(quoteAsset)

      quoteAssetDF = df[df[LBL.symbol].str[-idx:] == quoteAsset]

      baseVolLowTh = quoteAssetDF[LBL.baV].quantile(0.5)

      quoteVolHighTh = quoteAssetDF[LBL.qaV].quantile(0.5)   # 0.35 # 0.5

      quoteVolLowTh = quoteAssetDF[LBL.qaV].quantile(0.2)   # 0.1  # 0.2

      countLowTh = quoteAssetDF[LBL.cnt].quantile(0.5)

      for n in range(0, quoteAssetDF.shape[0]):

        if (
            quoteAssetDF.iloc[n][LBL.lastP] > MINIMUN_ASSET_PRICE[quoteAsset]
            and quoteAssetDF.iloc[n][LBL.lastP] < quoteAssetDF.iloc[n][LBL.askP]
            and quoteAssetDF.iloc[n][LBL.baV] > baseVolLowTh
            and quoteVolHighTh > quoteAssetDF.iloc[n][LBL.qaV] > quoteVolLowTh
            and quoteAssetDF.iloc[n][LBL.cnt] > countLowTh
           ):

          timeDiffFlag = TimeDiff.Evaluate(quoteAssetDF.iloc[n][LBL.Ctime])

          if timeDiffFlag:

            symbol.append(quoteAssetDF.iloc[n][LBL.symbol])

            currentPrice.append(quoteAssetDF.iloc[n][LBL.lastP])

            percentChanged.append(quoteAssetDF.iloc[n][LBL.pChP])

          else:

            print('log: Ticker out of time range' + ' ' + quoteAssetDF.iloc[n][LBL.symbol])

    if symbol:

      topArray = [symbol, currentPrice, percentChanged]

    return topArray

