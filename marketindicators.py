from indicatorsdigest import Digest
from analyzemarket import AnalyzeMarket
from indicatorsanalyze import AnalyzeIndicator


class MarketIndicators(object):

  def Results(df):

    price = Digest.LastPrice(df)

    MaxMin = Digest.MaxMin(df)

    macdDataAll = Digest.MACD(df)

    indicators = AnalyzeMarket.Data(df, macdDataAll)

    emaRefResults = AnalyzeIndicator.EMAReference(df)

    emaSupportResults = AnalyzeIndicator.EMASupport(df, emaRefResults[0], macdDataAll)

    marketSentiment = AnalyzeMarket.Sentiment(df, macdDataAll, emaRefResults, emaSupportResults)

    return  price, MaxMin, indicators, marketSentiment, emaRefResults, emaSupportResults

