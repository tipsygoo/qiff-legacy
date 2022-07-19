from labels import LBL

from filesystem.files_io import readJson

from exchangeinfo import Exchange

from topassets import TopObject, Tops, Filter
from blacklisting import BlackList, WhiteList

from sniffFunctions import Sniff
from sniffexchangeFunctions import SniffExchangeUpdate

from config.cft.assets import QUOTE_ASSETS
from config.cft.directories import JSON_OBJECTS_FOLDER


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

    topData = readJson(JSON_OBJECTS_FOLDER, 'top.json')

    currentAssets = []

    blkMarkets, blkObject, whtMarkets = controlListsData()

    # currentAssets = Filter.HighVols(df, blkMarkets, QUOTE_ASSETS)
    currentAssets = Filter.QuoteVolWindow(df, blkMarkets, QUOTE_ASSETS)

    if currentAssets:

      newBlkItemFlag, ageVerification = Tops.Classify(currentAssets, blkMarkets, blkObject, whtMarkets)

      if ageVerification:

        blkMarkets = processBlackMarkets(blkMarkets, newBlkItemFlag)

        # currentAssets = Filter.HighVols(df, blkMarkets, QUOTE_ASSETS)
        currentAssets = Filter.QuoteVolWindow(df, blkMarkets, QUOTE_ASSETS)

        TopObject.Dump(topData, currentAssets)

        topMarkets, topPercentChange = ProcessSniffFiles.RemoveActiveSniffers()

        exchangeSymbols = Exchange.Symbols()

        for market, percentChange in zip(topMarkets, topPercentChange):

          filters = Exchange.MarketFilters(market, exchangeSymbols)

          precisions = Exchange.MarketPrecisions(market, exchangeSymbols)

          ProcessSniffFiles.BuildAndSave(market, percentChange, filters, precisions, avgChange = df[LBL.pChP].mean())

