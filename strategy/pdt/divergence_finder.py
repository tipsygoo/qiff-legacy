from common.helpers import Helper

from exchangeinfo import Exchange

from strategy.pdt.signal_processing import RawSignalProcessing

from config.pdt.trade import DVG_PROFIT_MARGIN
from config.pdt.assets import DVG_QUOTE_ASSETS, DVG_STABLE_COINS, DVG_PRICE_REF_QUOTE_ASSET


class DivergenceDataFrame():

  def InsertExtraColumns(df, exchangeSymbols):

    df['Tradable'] = df['Symbol'].apply(lambda x: Helper.IsTradable(x, exchangeSymbols))

    df['Base Asset'] = df['Symbol'].apply(lambda x: Helper.GetBaseAsset(x, DVG_QUOTE_ASSETS))

    df['Quote Asset'] = df['Symbol'].apply(lambda x: Helper.GetQuoteAsset(x, DVG_QUOTE_ASSETS))

    return df

class DivergenceFilters():

  def FilterOutMarkets(df):

    df = df[(df['Quote Asset'] != False) & (df['Base Asset'] != False) & (df['Tradable'] != False) & (df['Count'] != 0)]

    return df

  def GetAllUniqueBaseAssets(df):

    return list(df.drop_duplicates('Base Asset')['Base Asset'].values)

  def GetQuoteAssetsMarketPrice(df):

    price = {}

    for asset in DVG_QUOTE_ASSETS:

      if asset not in DVG_STABLE_COINS:

        market = asset + DVG_PRICE_REF_QUOTE_ASSET

        price[market] = df[df['Symbol'] == market]['Last Price'].values[0]

    return price


class Divergence():

  def PreProcessing(df):

    df = DivergenceDataFrame.InsertExtraColumns(df, Exchange.Symbols())

    refPrices = DivergenceFilters.GetQuoteAssetsMarketPrice(df)

    filteredDf = DivergenceFilters.FilterOutMarkets(df)

    uniqueBaseAssets = DivergenceFilters.GetAllUniqueBaseAssets(filteredDf)

    return filteredDf, uniqueBaseAssets, refPrices

  def EqualizePrices(quoteAssets, lastPrices, refPrices):

    normPrices = []

    for asset, price in zip(quoteAssets, lastPrices):

      if asset not in DVG_STABLE_COINS:

        refMarket = asset + DVG_PRICE_REF_QUOTE_ASSET

        normPrices += [refPrices[refMarket] * price]

      else:

        normPrices += [price]

    return normPrices

  def SignalGenerator(asset, qa, lp, np, df):

    deltaMargin = (max(np) / min(np)) - 1 if min(np) else 0

    if deltaMargin and deltaMargin > DVG_PROFIT_MARGIN:

      bqa = qa[np.index(min(np))] ; bp = lp[np.index(min(np))] ; bmkt = asset+bqa

      sqa = qa[np.index(max(np))] ; sp = lp[np.index(max(np))] ; smkt = asset+sqa

      if (bqa in DVG_STABLE_COINS and sqa != 'USDT') or (bqa == 'BTC' and sqa not in DVG_STABLE_COINS) or (bqa == 'ETH' and sqa !=  'BTC' and sqa not in DVG_STABLE_COINS):

        swapMkt = sqa+bqa ; swapSide = 'SELL'

      else:

        swapMkt = bqa+sqa ; swapSide = 'BUY'

      swapPrice = df[df['Symbol'] == swapMkt]['Last Price'].values[0]

      return ['BUY', bmkt, bp, 'SELL', smkt, sp, swapSide, swapMkt, swapPrice, round(deltaMargin, 4)]


class DivergenceFinder():

  def CreateSignalFileFromRawSignal(rawSignals):

    exSymbols = Exchange.Symbols()

    for rawSignal in rawSignals:

      RawSignalProcessing.BuildAndSaveSignalFile(rawSignal, DVG_QUOTE_ASSETS, exSymbols)

  def ExploreNewSignals(df):

    filteredDf, uniqueBaseAssets, refPrices = Divergence.PreProcessing(df)

    rawSignals = []

    for asset in uniqueBaseAssets:

      quoteAssets = list(filteredDf[filteredDf['Base Asset'] == asset]['Quote Asset'].values)

      lastPrices = list(filteredDf[filteredDf['Base Asset'] == asset]['Last Price'].values)

      normPrices = Divergence.EqualizePrices(quoteAssets, lastPrices, refPrices)

      signal = Divergence.SignalGenerator(asset, quoteAssets, lastPrices, normPrices, filteredDf)

      if signal:

        rawSignals += [signal]

    freshRawSignals = RawSignalProcessing.RemoveActiveSignals(rawSignals)

    return freshRawSignals

