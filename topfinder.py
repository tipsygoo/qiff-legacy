from labels import LBL
from notify import Notify
from helpers import Stamp

from dataframes import DataFrame
from jsonobjects import JsonObjects

from exchangeinfo import Exchange
from binance import Binance, BinanceAccount

from topassets import TopObject, Tops, Filter
from blacklisting import BlackList, WhiteList

from sniffFunctions import Sniff
from sniffexchangeFunctions import SniffExchangeUpdate

from ktheaders import tickersOriginalHeaders, tickersCustomHeaders, tickerNumericHeaders

from config import quoteAssets


# def getOpenOrders():

#   openMarkets = []

#   response, submitFlag = BinanceAccount.OpenOrders()

#   if submitFlag:

#     for order in response:

#         openMarkets.append(order['symbol'])

#   else:

#     print('log: Could not connect to binance API to get open orders => ', response)

#   return openMarkets

# def removeMarketIfOrderIsOpen(currentAssets):

#   openMarkets = getOpenOrders()

#   if openMarkets:

#     for market in openMarkets:

#       if market in currentAssets[0]:

#         idx = currentAssets[0].index(market)

#         listsInCurrentAssets = len(currentAssets)

#         for n in range(0, listsInCurrentAssets):

#           del currentAssets[n][idx]

#         print('log: Market removed by Open Orders: ' + market)

#   return currentAssets

def sniffConstruction(topMarkets, topPercentChange, exInfo, avgChange):

  for market, percentChange in zip(topMarkets, topPercentChange):

    sniffData = Sniff.Construct(market)

    filters = Exchange.ParseFilters(market, exInfo)

    precisions = Exchange.ParsePrecisions(market, exInfo)

    sniffData[market] = SniffExchangeUpdate.Filters(sniffData[market], filters)

    sniffData[market] = SniffExchangeUpdate.Precisions(sniffData[market], precisions)

    sniffData[market] = Sniff.SetAvgChange(sniffData[market], round(avgChange, 4))

    sniffData[market] = Sniff.SetMarketChange(sniffData[market], round(percentChange, 4))

    Sniff.Save(sniffData, market)

def consolidateInformationAndSaveNewSniffers(avgChange):

  exInfo = Exchange.ReadInfo()

  topMarkets = TopObject.GetMarketsList()

  topPercentChange = TopObject.GetMarketsPercentChange()

  activeSniffers = Sniff.GetList()

  topMarkets, topPercentChange = Tops.RemoveActiveSniffersFromTopMarkets(activeSniffers, topMarkets, topPercentChange)

  if topMarkets: 

    sniffConstruction(topMarkets, topPercentChange, exInfo, avgChange)

  # else:

  #   message = Notify.SetMessage(['No new top markets to process after checking active sniffers'])

  #   Notify.Send(message)

class TopFinder(object):

  # def ConstructTickersDf():

  #   response, submit = Binance.GetTickers24() 

  #   if submit:

  #     df = DataFrame.Construct(response,
  #                              tickersOriginalHeaders, 
  #                              tickersCustomHeaders,
  #                              tickerNumericHeaders
  #                             )

  #     df = DataFrame.NormPrices(df)

  #     return df, submit

  #   print(Stamp.CurrentISO() + ' ' + response + ' ' + '@TopFoinder.ConstructTickerDf')

  #   return response, submit

  def Explore(df, saveNewSniffers = True):

    topData = JsonObjects.Load('top')

    currentAssets = []

    # response, submitFlag = Binance.GetTickers24() 

    # if submitFlag:

    #   df = DataFrame.Construct(
    #                             response,
    #                             tickersOriginalHeaders, 
    #                             tickersCustomHeaders,
    #                             tickerNumericHeaders
    #                           )

    # df = DataFrame.NormPrices(df)

    avgChange = df[LBL.pChP].mean()

    blkMarkets = BlackList.Read()

    blkObject = BlackList.ObjectData()

    whtMarkets = WhiteList.Read()

    # currentAssets = Filter.HighVols(df, blkMarkets, quoteAssets)
    currentAssets = Filter.QuoteVolWindow(df, blkMarkets, quoteAssets)

    if currentAssets:

      newBlkItemFlag, ageVerification = Tops.Classify(currentAssets, blkMarkets, blkObject, whtMarkets)

      if ageVerification:

        if newBlkItemFlag:

          blkMarkets = BlackList.Read()

        blkMarkets = BlackList.IncludePermanentBlkMarkets(blkMarkets)

        blkMarkets = BlackList.RemoveTemporaryWhtMarkets(blkMarkets)

        # currentAssets = Filter.HighVols(df, blkMarkets, quoteAssets)
        currentAssets = Filter.QuoteVolWindow(df, blkMarkets, quoteAssets)

        TopObject.Dump(topData, currentAssets)

        if saveNewSniffers:

          consolidateInformationAndSaveNewSniffers(avgChange)

    # else:

    #   message = Notify.SetMessage(['No new top markets to process after filter'])

    #   Notify.Send(message)

    # else:

    #   message = Notify.SetMessage(['Could not connect to Binance API to get 24h tickers'])

    #   Notify.Send(message)


if __name__ == "__main__":

  df, submit = TopFinder.ConstructTickersDf()

  submit and TopFinder.Explore(df)

