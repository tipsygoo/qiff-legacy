from common import helper


def includeTradable(df, symbols):
    """
    Append tradable column to tickers dataset.

    Parameters
    ----------
        df (pandas DataFrame): markets' tickers dataset
        symbols (dict): exchange symbols information

    Returns
    ----------
        panadas DataFrame
    """
    df['Tradable'] = df['Symbol'].apply(lambda x: helper.tradable(x, symbols))

    return df

def includeCloseTimeLag(df):
    """
    Append 'Close Time Lag' column to tickers dataset.

    Parameters
    ----------
        df (panadas DataFrame): markets' tickers dataset

    Returns
    ----------
        panadas DataFrame
    """
    df['Close Time Lag'] = df['Close Time'].apply(lambda x: helper.isCloseTimeLagging(x))

    return df

def includeAssets(df, assets):
    """
    Append market data as "quote" and "base" assets columns.

    Parameters
    ----------
        df (pandas DataFrame): markets' tickers dataset
        assets (list): quote assets currently configured for trading

    Returns
    ----------
        panadas DataFrame
    """
    df['Base Asset'] = df['Symbol'].apply(lambda x: helper.extractBaseAsset(x, assets))
    df['Quote Asset'] = df['Symbol'].apply(lambda x: helper.extractQuoteAsset(x, assets))

    return df
