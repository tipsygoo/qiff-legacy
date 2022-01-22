from labels import LBL
# from notify import Notify
# from helpers import Stamp

# from dataframes import DataFrame
from jsonobjects import JsonObjects

from exchangeinfo import Exchange
# from binance import Binance, BinanceAccount

from topassets import TopObject, Tops, Filter
from blacklisting import BlackList, WhiteList

from sniffFunctions import Sniff
from sniffexchangeFunctions import SniffExchangeUpdate

# from ktheaders import tickersOriginalHeaders, tickersCustomHeaders, tickerNumericHeaders

from config import quoteAssets


# def sniffConstruction(topMarkets, topPercentChange, exInfo, avgChange):

#   for market, percentChange in zip(topMarkets, topPercentChange):

#     sniffData = Sniff.Construct(market)

#     filters = Exchange.ParseFilters(market, exInfo)

#     precisions = Exchange.ParsePrecisions(market, exInfo)

#     sniffData[market] = SniffExchangeUpdate.Filters(sniffData[market], filters)

#     sniffData[market] = SniffExchangeUpdate.Precisions(sniffData[market], precisions)

#     sniffData[market] = Sniff.SetAvgChange(sniffData[market], round(avgChange, 4))

#     sniffData[market] = Sniff.SetMarketChange(sniffData[market], round(percentChange, 4))

#     Sniff.Save(sniffData, market)

# def consolidateInformationAndSaveNewSniffers(avgChange):

#   exInfo = Exchange.ReadInfo()

#   topMarkets = TopObject.GetMarketsList()

#   topPercentChange = TopObject.GetMarketsPercentChange()

#   activeSniffers = Sniff.GetList()

#   topMarkets, topPercentChange = Tops.RemoveActiveSniffersFromTopMarkets(activeSniffers, topMarkets, topPercentChange)

#   if topMarkets: 

#     sniffConstruction(topMarkets, topPercentChange, exInfo, avgChange)

  # else:

  #   message = Notify.SetMessage(['No new top markets to process after checking active sniffers'])

  #   Notify.Send(message)

def controlListsData():

  blkMarkets = BlackList.Read()

  blkObject = BlackList.ObjectData()

  whtMarkets = WhiteList.Read()

  return blkMarkets, blkObject, whtMarkets

def processBlackMarkets(blackMarkets, newBlackItemFlag):

  blkMarkets = BlackList.Read() if newBlackItemFlag else blackMarkets

  blkMarkets = BlackList.IncludePermanentBlkMarkets(blkMarkets)

  blkMarkets = BlackList.RemoveTemporaryWhtMarkets(blkMarkets)

  return blkMarkets


class ProcessSniffFiles():

  def RemoveActiveSniffers():

    topMarkets = TopObject.GetMarketsList()

    topPercentChange = TopObject.GetMarketsPercentChange()

    activeSniffers = Sniff.GetList()

    topMarkets, topPercentChange = Tops.RemoveActiveSniffersFromTopMarkets(activeSniffers, topMarkets, topPercentChange)

    return topMarkets, topPercentChange

  def BuildAndSave(market, percentChange, filters, precisions, avgChange):

    sniffData = Sniff.Construct(market)

    sniffData[market] = SniffExchangeUpdate.Filters(sniffData[market], filters)

    sniffData[market] = SniffExchangeUpdate.Precisions(sniffData[market], precisions)

    sniffData[market] = Sniff.SetMarketChange(sniffData[market], round(percentChange, 4))

    sniffData[market] = Sniff.SetAvgChange(sniffData[market], round(avgChange, 4))

    Sniff.Save(sniffData, market)


class TopFinder():

  def Explore(df):

    topData = JsonObjects.Load('top')

    currentAssets = []

    blkMarkets, blkObject, whtMarkets = controlListsData()

    # currentAssets = Filter.HighVols(df, blkMarkets, quoteAssets)
    currentAssets = Filter.QuoteVolWindow(df, blkMarkets, quoteAssets)

    if currentAssets:

      newBlkItemFlag, ageVerification = Tops.Classify(currentAssets, blkMarkets, blkObject, whtMarkets)

      if ageVerification:

        # if newBlkItemFlag:

        #   blkMarkets = BlackList.Read()

        # blkMarkets = BlackList.IncludePermanentBlkMarkets(blkMarkets)

        # blkMarkets = BlackList.RemoveTemporaryWhtMarkets(blkMarkets)

        # currentAssets = Filter.HighVols(df, blkMarkets, quoteAssets)

        blkMarkets = processBlackMarkets(blkMarkets, newBlkItemFlag)

        currentAssets = Filter.QuoteVolWindow(df, blkMarkets, quoteAssets)

        TopObject.Dump(topData, currentAssets)

        # if saveNewSniffers:

        topMarkets, topPercentChange = ProcessSniffFiles.RemoveActiveSniffers()

        exchangeSymbols = Exchange.Symbols()

        for market, percentChange in zip(topMarkets, topPercentChange):

          filters = Exchange.MarketFilters(market, exchangeSymbols)

          precisions = Exchange.MarketPrecisions(market, exchangeSymbols)

          ProcessSniffFiles.BuildAndSave(market, percentChange, filters, precisions, avgChange = df[LBL.pChP].mean())
        # consolidateInformationAndSaveNewSniffers(avgChange)

    # else:

    #   message = Notify.SetMessage(['No new top markets to process after filter'])

    #   Notify.Send(message)

    # else:

    #   message = Notify.SetMessage(['Could not connect to Binance API to get 24h tickers'])

    #   Notify.Send(message)


# if __name__ == "__main__":

#   df, submit = TopFinder.ConstructTickersDf()

#   submit and TopFinder.Explore(df)

