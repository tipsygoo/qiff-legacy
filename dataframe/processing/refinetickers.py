from common import helper

from exchange.kucoin import kucoin_symbols_parser
from controllers.exinfo_controllers import exinfo_read

from config.strategy.cft.assets import VOL_QUANTILES, PRICE_QUANTILES


def inactiveMarkets(df):
    """
    Keep markets in dataset that are tradable.

    Market is active in exchange and it's quote asset is set in configurion file.

    Parameters
    ----------
        df (pandas DataFrame): markets' tickers dataset.

    Returns
    ----------
        pandas DataFrame
    """
    df = df[(df['Quote Asset'] != False) & (df['Base Asset'] != False) & (df['Tradable'] != False) & (df['Count'] != 0)].reset_index(drop=True)

    return df

def filterPrice(df, assets):
    """
    Remove markets by price threashold according to the quantile configured for each quote asset.

    Parameters
    ----------
        df (pandas DataFrame): markets' tickers dataset.
        assets (list): quote assets currently available for trading.

    Returns
    ----------
        pandas DataFrame
    """
    for asset in assets:
        lowQuantile = df[df['Quote Asset'] == asset]['Last Price'].quantile(PRICE_QUANTILES[asset].low)
        highQuantile = df[df['Quote Asset'] == asset]['Last Price'].quantile(PRICE_QUANTILES[asset].high)
        mask = (df[df['Quote Asset'] == asset]['Last Price'] > lowQuantile) & \
                (df[df['Quote Asset'] == asset]['Last Price'] < highQuantile)
        df.loc[mask.index, 'Price Filter'] = mask

    df = df[df['Price Filter'] == True].reset_index(drop=True)
    df.drop('Price Filter', axis=1)

    return df

def filterQuoteVolume(df, assets):
    """
    Remove markets by quote volume threasholds according to quantile values configured for each quote asset.
    
    Parameters
    ----------
        df (pandas DataFrame): markets' tickers dataset.
        assets (list): quote assets currently available for trading.

    Returns
    ----------
        pandas DataFrame
    """
    for asset in assets:
        lowQuantile = df[df['Quote Asset'] == asset]['Quote Asset Volume'].quantile(VOL_QUANTILES[asset].low)
        highQuantile = df[df['Quote Asset'] == asset]['Quote Asset Volume'].quantile(VOL_QUANTILES[asset].high)
        mask = (df[df['Quote Asset'] == asset]['Quote Asset Volume'] > lowQuantile) & \
                (df[df['Quote Asset'] == asset]['Quote Asset Volume'] < highQuantile)
        df.loc[mask.index, 'Vol Filter'] = mask

    df = df[df['Vol Filter'] == True].reset_index(drop=True)
    df.drop('Vol Filter', axis=1)

    return df

def filterOutOfRange(df):
    """
    Remove markets in dataset with close-time seconds out of range.

    Parameters
    ----------
        df (pandas DataFrame): markets' tickers dataset.

    Returns
    ----------
        pandas DataFrame
    """
    df = df[df['Close Time Lag'] == False].reset_index(drop=True)

    return df

def filterList(df, control):
    """
    Remove markets from dataset if they are in a control list.

    Parameters
    ----------
        df (pandas DataFrame): markets' tickers dataset.
        control (list): list of markets to be removed from dataset.

    Returns
    ----------
        pandas DataFrame
    """
    mask = df['Symbol'].isin(control)
    df = df[~mask].reset_index(drop=True)

    return df

def matchKucoinBaseAssets(df):
    """
    Compare base assets with those listed and active in kucoin exchange.

    Parameters
    ----------
        df (pandas DataFrame): markets' tickers dataset.

    Returns
    ----------
        pandas DataFrame
    """
    symbols = exinfo_read.kucoinSymbols()
    kucoinBaseAssets = kucoin_symbols_parser.tradingBaseAssets(symbols)
    kucoinMask = df['Base Asset'].isin(kucoinBaseAssets)
    #Keep laverage tokens
    lvgtMask = df['Symbol'].apply(lambda x: helper.lvgt(x))

    mask = kucoinMask + lvgtMask
    df = df[mask].reset_index(drop=True)

    return df

def removeLaverageTokens(df):
    """
    Filter out laverage tokens.

    Parameters
    ----------
        df (pandas DataFrame): markets' tickers dataset.

    Returns
    ----------
        pandas DataFrame
    """
    mask = df['Symbol'].apply(lambda x: helper.lvgt(x))
    df = df[~mask].reset_index(drop=True)

    return df
