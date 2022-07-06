from common.helpers import Helper

from config.filters import VOL_QUANTILE, PRICE_QUANTILE


def additionalColumns(df, exSymbols, quoteAssets):
    df['Tradable'] = df['Symbol'].apply(lambda x: Helper.IsTradable(x, exSymbols))
    df['Base Asset'] = df['Symbol'].apply(lambda x: Helper.GetBaseAsset(x, quoteAssets))
    df['Quote Asset'] = df['Symbol'].apply(lambda x: Helper.GetQuoteAsset(x, quoteAssets))

    return df

def filterInactiveMarkets(df):
    df = df[(df['Quote Asset'] != False) & (df['Base Asset'] != False) & (df['Tradable'] != False) & (df['Count'] != 0)].reset_index(drop=True)

    return df

def filterByVolume(df, quoteAssets):
    for qa in quoteAssets:
        quantile = df[df['Quote Asset'] == qa]['Quote Asset Volume'].quantile(VOL_QUANTILE[qa])
        mask = df[df['Quote Asset'] == qa]['Quote Asset Volume'] <= quantile
        df.loc[mask.index, 'Vol Filter'] = mask

    return df[df['Vol Filter'] != True].reset_index(drop=True)

def filterByPrice(df, quoteAssets):
    for qa in quoteAssets:
        quantile = df[df['Quote Asset'] == qa]['Last Price'].quantile(PRICE_QUANTILE[qa])
        mask = df[df['Quote Asset'] == qa]['Last Price'] <= quantile
        df.loc[mask.index, 'Price Filter'] = mask

    return df[df['Price Filter'] != True].reset_index(drop=True)

def removeBlackListedMarkets(df, blackList):
    mask = df['Symbol'].isin(blackList)
    df = df[~mask]

    return df

def initialize(df, exSymbols, quoteAssets):
    df = additionalColumns(df, exSymbols, quoteAssets)
    df = filterInactiveMarkets(df)

    return df
