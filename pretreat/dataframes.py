from common.helpers import Helper


class Tickers24h(object):

  def __init__(self):
    pass

  def InsertExtraColumns(df, exSymbols, quoteAssets):

    df['Tradable'] = df['Symbol'].apply(lambda x: Helper.IsTradable(x, exSymbols))
    df['Base Asset'] = df['Symbol'].apply(lambda x: Helper.GetBaseAsset(x, quoteAssets))
    df['Quote Asset'] = df['Symbol'].apply(lambda x: Helper.GetQuoteAsset(x, quoteAssets))

    return df

  def FilteroutMarkets(df):

    df = df[(df['Quote Asset'] != False) & (df['Base Asset'] != False) & (df['Tradable'] != False) & (df['Count'] != 0)].reset_index(drop=True)

    return df


def processTickers24h(df, exSymbols, quoteAssets):

  df = Tickers24h.InsertExtraColumns(df, exSymbols, quoteAssets)
  df = Tickers24h.FilteroutMarkets(df)

  return df
