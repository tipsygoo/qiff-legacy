from indicatorsdigest import Digest
from indicatorsanalyze import Analyze
from analyzemarket import AnalyzeMarket


class MarketIndicators(object):

  def Results(df):

    price = Digest.LastPrice(df)

    MaxMin = Digest.MaxMin(df)

    macdDataAll = Digest.MACD(df)

    indicators = AnalyzeMarket.Data(df, macdDataAll)

    emaRefResults = Analyze.EMAReference(df)

    emaSupportResults = Analyze.EMASupport(df, emaRefResults[0], macdDataAll)

    marketSentiment = AnalyzeMarket.Sentiment(df, macdDataAll, emaRefResults, emaSupportResults)

    return  price, MaxMin, indicators, marketSentiment, emaRefResults, emaSupportResults

