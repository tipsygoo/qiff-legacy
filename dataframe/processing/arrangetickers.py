from common import helper


def includeTradable(df, symbols):
    """
    Append tradable column to tickers dataset.

    Args:
        df (pandas DataFrame): markets' tickers dataset
        symbols (dict): exchange symbols information

    Returns:
        panadas DataFrame
    """
    df['Tradable'] = df['Symbol'].apply(lambda x: helper.tradable(x, symbols))

    return df

def includeCtimeOut(df):
    """
    Append 'Ctime Out' column to tickers dataset.

    Args:
        df (panadas DataFrame): markets' tickers dataset

    Returns:
        panadas DataFrame
    """
    df['Ctime Out'] = df['Close Time'].apply(lambda x: helper.closetimeOutOfRange(x))

    return df

def includeAssets(df, assets):
    """
    Append market data as "quote" and "base" assets columns.

    Args:
        df (pandas DataFrame): markets' tickers dataset
        assets (list): quote assets currently configured for trading

    Returns:
        panadas DataFrame
    """
    df['Base Asset'] = df['Symbol'].apply(lambda x: helper.extractBaseAsset(x, assets))
    df['Quote Asset'] = df['Symbol'].apply(lambda x: helper.extractQuoteAsset(x, assets))

    return df
