from config.cft.assets import VOL_QUANTILE, PRICE_QUANTILE


def keepTradableMarkets(df):
    """
    Keep markets in dataset which are tradable. Market is active in exchange and it's quote asset is set in configurion file.

    Args:
        df (pandas DataFrame): markets' tickers dataset

    Returns:
        pandas DataFrame
    """
    df = df[(df['Quote Asset'] != False) & (df['Base Asset'] != False) & (df['Tradable'] != False) & (df['Count'] != 0)].reset_index(drop=True)

    return df

def filterPrice(df, assets):
    """
    Remove markets by price threashold according to the quantile configured for each quote asset.

    Args:
        df (pandas DataFrame): markets' tickers dataset
        assets (list): quote assets currently available for trading

    Returns:
        pandas DataFrame
    """
    for asset in assets:
        quantile = df[df['Quote Asset'] == asset]['Last Price'].quantile(PRICE_QUANTILE[asset])
        mask = df[df['Quote Asset'] == asset]['Last Price'] > quantile
        df.loc[mask.index, 'Price Filter'] = mask

    df = df[df['Price Filter'] == True].reset_index(drop=True)

    return df

def filterLowQuoteVolume(df, assets):
    """
    Remove markets by low volume activity according to the quantile configured for each quote asset.

    Args:
        df (pandas DataFrame): markets' tickers dataset
        assets (list): quote assets currently available for trading

    Returns:
        pandas DataFrame
    """
    for asset in assets:
        quantile = df[df['Quote Asset'] == asset]['Quote Asset Volume'].quantile(VOL_QUANTILE[asset])
        mask = df[df['Quote Asset'] == asset]['Quote Asset Volume'] > quantile
        df.loc[mask.index, 'Vol Filter'] = mask

    df = df[df['Vol Filter'] == True].reset_index(drop=True)

    return df

def filterOutOfRange(df):
    """
    Remove markets in dataset with close-time delta seconds out of range.

    Args:
        df (pandas DataFrame): markets' tickers dataset

    Returns:
        pandas DataFrame
    """
    df = df[df['Ctime Out'] == False].reset_index(drop=True)

    return df

def filterList(df, controlList):
    """
    Remove markets from dataset if they are in control list.

    Args:
        df (pandas DataFrame): markets' tickers dataset
        controlList (list): list of markets to be removed from dataset

    Returns:
        pandas DataFrame
    """
    mask = df['Symbol'].isin(controlList)
    df = df[~mask]

    return df
